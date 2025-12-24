import os
import sys
import urllib.request
import zipfile
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent
NDL_DIR = BASE_DIR / "ndlkotenocr_cli"
TEXT_REC_DIR = NDL_DIR / "src" / "text_kotenseki_recognition"
LAYOUT_MODELS_DIR = NDL_DIR / "src" / "ndl_kotenseki_layout" / "models"

# URLs
MODEL_VER2_URL = "https://lab.ndl.go.jp/dataset/ndlkotensekiocr/trocr/model-ver2.zip"
LAYOUT_MODEL_URL = "https://lab.ndl.go.jp/dataset/ndlkotensekiocr/layoutmodel/ndl_kotenseki_layout_ver3.pth"

def download_file(url, dest_path):
    if dest_path.exists():
        print(f"File already exists: {dest_path}")
        return
    print(f"Downloading {url} to {dest_path}...")
    try:
        urllib.request.urlretrieve(url, dest_path)
        print("Download complete.")
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        sys.exit(1)

def unzip_file(zip_path, extract_to):
    print(f"Unzipping {zip_path} to {extract_to}...")
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        print("Unzip complete.")
    except Exception as e:
        print(f"Error unzipping {zip_path}: {e}")
        sys.exit(1)

def main():
    print("Starting model download...")
    
    # Create directories if they don't exist
    LAYOUT_MODELS_DIR.mkdir(parents=True, exist_ok=True)
    TEXT_REC_DIR.mkdir(parents=True, exist_ok=True)

    # Download Layout Model
    layout_model_path = LAYOUT_MODELS_DIR / "ndl_kotenseki_layout_ver3.pth"
    download_file(LAYOUT_MODEL_URL, layout_model_path)

    # Download Text Recognition Model
    text_rec_zip_path = TEXT_REC_DIR / "model-ver2.zip"
    download_file(MODEL_VER2_URL, text_rec_zip_path)

    # Unzip Text Recognition Model
    # Check if unzipped folder exists to avoid re-unzipping
    if not (TEXT_REC_DIR / "model-ver2").exists():
        unzip_file(text_rec_zip_path, TEXT_REC_DIR)
    else:
        print("Text recognition model already unzipped.")

    print("\nModel download completed successfully!")

if __name__ == "__main__":
    main()
