import os
import sys
import shutil
import json
import asyncio
import logging
from pathlib import Path
from typing import List

from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from typing import Optional
from dotenv import load_dotenv

load_dotenv()

# Directories
BASE_DIR = Path(__file__).resolve().parent
NDL_DIR = BASE_DIR / "ndlkotenocr_cli"

SETTINGS_FILE = BASE_DIR / "api_config.json"

class Settings(BaseModel):
    pass # No settings for now

def load_settings() -> Settings:
    if SETTINGS_FILE.exists():
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return Settings(**data)
        except Exception as e:
            logger.error(f"Failed to load settings: {e}")
            return Settings()
    return Settings()

def save_settings(settings: Settings):
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            f.write(settings.model_dump_json(indent=2))
    except Exception as e:
        logger.error(f"Failed to save settings: {e}")
        raise e

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('app.log')
    ]
)
logger = logging.getLogger(__name__)

# Add ndlkotenocr_cli to sys.path
# sys.path.insert(0, str(NDL_DIR)) # No longer needed for in-process execution
# sys.path.insert(0, str(NDL_DIR)) # No longer needed for in-process execution

# try:
#     from cli.core import OcrInferencer
#     from cli.core import utils
#     logger.info("Successfully imported ndlkotenocr_cli")
# except ImportError as e:
#     logger.error(f"Error importing ndlkotenocr_cli: {e}")
#     # We continue to allow the app to start even if OCR fails, for debugging
#     OcrInferencer = None

app = FastAPI()

# CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

from fastapi.responses import FileResponse

@app.get("/")
async def read_index():
    return FileResponse('static/index.html')

# Directories
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "outputs"
UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)



class SettingsUpdate(BaseModel):
    pass
    # openai_api_key: Optional[str] = None
    # gemini_api_key: Optional[str] = None
    # default_provider: Optional[str] = None

@app.get("/api/settings")
async def get_settings():
    return {}

@app.post("/api/settings")
async def update_settings(update: SettingsUpdate):
    current = load_settings()
    # Keys removed
    # if update.openai_api_key is not None:
    #     current.openai_api_key = update.openai_api_key
    # if update.gemini_api_key is not None:
    #     current.gemini_api_key = update.gemini_api_key
    # if update.default_provider is not None:
    #     current.default_provider = update.default_provider
    
    save_settings(current)
    return {"status": "success", "message": "Settings saved"}

import uuid

@app.post("/api/ocr")
async def ocr_endpoint(file: UploadFile = File(...)):
    logger.info(f"Received OCR request for file: {file.filename}")
    
    # Generate unique ID for this request to avoid encoding issues with Japanese filenames
    request_id = str(uuid.uuid4())
    safe_filename = f"image{Path(file.filename).suffix}"
    
    # Create temp directories using UUID
    # Structure: uploads/temp_input/<uuid>/img/<safe_filename>
    # Output: outputs/<uuid>
    
    temp_input_dir = UPLOAD_DIR / "temp_input" / request_id
    img_dir = temp_input_dir / "img"
    img_dir.mkdir(parents=True, exist_ok=True)
    
    temp_output_dir = OUTPUT_DIR / request_id
    if temp_output_dir.exists():
        shutil.rmtree(temp_output_dir)
    # temp_output_dir.mkdir(parents=True, exist_ok=True) # Let CLI create it

    # Save uploaded file with safe name
    file_path = img_dir / safe_filename
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        logger.info(f"Saved file to {file_path}")
    except Exception as e:
        logger.error(f"Failed to save file: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")

    # Run OCR as subprocess
    try:
        logger.info("Starting OCR inference subprocess...")
        logger.info(f"Using python executable: {sys.executable}")
        
        config_file = NDL_DIR / "config_cuda.yml"
        cmd = [
            sys.executable,
            str(NDL_DIR / "main.py"),
            "infer",
            str(temp_input_dir),
            str(temp_output_dir),
            "-s", "s",
            "-a",
            "-c", str(config_file)
        ]
        
        logger.info(f"Running command: {' '.join(cmd)}")
        
        # Run subprocess
        process = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=str(NDL_DIR) 
        )
        
        stdout, stderr = await process.communicate()
        
        # Helper to decode bytes safely
        def decode_output(data: bytes) -> str:
            try:
                return data.decode('utf-8')
            except UnicodeDecodeError:
                try:
                    return data.decode('cp932')
                except UnicodeDecodeError:
                    return data.decode('utf-8', errors='replace')

        stdout_str = decode_output(stdout)
        stderr_str = decode_output(stderr)

        if process.returncode != 0:
            logger.error(f"OCR subprocess failed with code {process.returncode}")
            logger.error(f"Stdout: {stdout_str}")
            logger.error(f"Stderr: {stderr_str}")
            raise Exception(f"OCR subprocess failed: {stderr_str}")
            
        logger.info("OCR inference subprocess completed")
        logger.info(f"Stdout: {stdout_str}")

        # Construct path to the expected JSON output file
        # The CLI creates output structure: <output_root>/<input_dir_name>/json/<filename>.json
        # Here input_dir_name is request_id (the UUID)
        # filename is safe_filename without extension (e.g. "image")
        
        # Expected path: outputs/<uuid>/<uuid>/json/image.json
        
        json_filename = f"{safe_filename.split('.')[0]}.json"
        # Note: ndlkotenocr uses the directory name of the input root as the subfolder in output
        # We passed temp_input_dir which ends in request_id
        
        json_path = temp_output_dir / request_id / "json" / json_filename
        
        logger.info(f"Looking for JSON at: {json_path}")
        
        if not json_path.exists():
             # Fallback: try to find it recursively in the output dir
             logger.warning(f"Expected JSON path not found: {json_path}. Searching recursively...")
             found_jsons = list(temp_output_dir.rglob("*.json"))
             if found_jsons:
                 # Sort by modification time, newest first just in case
                 found_jsons.sort(key=lambda p: p.stat().st_mtime, reverse=True)
                 json_path = found_jsons[0]
                 logger.info(f"Found JSON via recursive search: {json_path}")
             else:
                 logger.error("OCR output JSON not found")
                 raise HTTPException(status_code=500, detail="OCR output not found.")

        try:
            with open(json_path, "r", encoding="utf-8") as f:
                result = json.load(f)
        except UnicodeDecodeError:
            logger.warning(f"Failed to read JSON with utf-8, retrying with cp932: {json_path}")
            with open(json_path, "r", encoding="cp932") as f:
                result = json.load(f)
        
        return result

    except Exception as e:
        logger.error(f"OCR execution failed: {e}")
        raise HTTPException(status_code=500, detail=f"OCR execution failed: {str(e)}")
    finally:
        # Cleanup temporary directories
        try:
            if temp_input_dir.exists():
                shutil.rmtree(temp_input_dir)
            # We might want to keep output for debugging, but for now let's clean it up or leave it?
            # Let's leave output for now or maybe clean it up to save space.
            # Given the user had issues, keeping it might be better for debugging if it fails again.
            # But if it succeeds, we should probably clean up.
            # For now, I'll leave it commented out to be safe, or maybe just log it.
            pass 
        except Exception as cleanup_error:
            logger.warning(f"Failed to cleanup temp dirs: {cleanup_error}")



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
