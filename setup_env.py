import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent
NDL_DIR = BASE_DIR / "ndlkotenocr_cli"
TEXT_REC_DIR = NDL_DIR / "src" / "text_kotenseki_recognition"
LAYOUT_MODELS_DIR = NDL_DIR / "src" / "ndl_kotenseki_layout" / "models"

# URLs
MODEL_VER2_URL = "https://lab.ndl.go.jp/dataset/ndlkotensekiocr/trocr/model-ver2.zip"
LAYOUT_MODEL_URL = "https://lab.ndl.go.jp/dataset/ndlkotensekiocr/layoutmodel/ndl_kotenseki_layout_ver3.pth"

def install_package(package, args=None):
    cmd = [sys.executable, "-m", "pip", "install", package]
    if args:
        cmd.extend(args)
    subprocess.check_call(cmd)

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
    print("Starting environment setup...")

    # 1. Install Dependencies
    print("\n--- Installing Dependencies ---")
    
    # Fix for LMDB on Windows
    os.environ["LMDB_PURE"] = "1"
    
    # Install PyTorch first
    print("Installing PyTorch...")
    # Using standard install. If user has GPU, they might need to reinstall with CUDA support manually
    # or we can try to install a specific version. For now, let's stick to standard.
    try:
        import torch
        print(f"PyTorch {torch.__version__} already installed.")
    except ImportError:
        install_package("torch")
        install_package("torchvision")

    # Install OpenMMLab packages using mim
    print("Installing OpenMMLab packages...")
    try:
        import mmcv
        print(f"mmcv {mmcv.__version__} already installed.")
    except ImportError:
        install_package("openmim")
        subprocess.check_call(["mim", "install", "mmcv==2.1.0"])
        # mmdet and mmpretrain will be installed via requirements or mim
        subprocess.check_call(["mim", "install", "mmdet==3.3.0"])
        subprocess.check_call(["mim", "install", "mmpretrain==1.2.0"])

    # Install other requirements from file, filtering out ones we just installed or problematic ones
    req_path = NDL_DIR / "requirements.txt"
    if req_path.exists():
        print(f"Installing dependencies from {req_path}...")
        with open(req_path, 'r') as f:
            reqs = f.readlines()
        
        for req in reqs:
            req = req.strip()
            if not req or req.startswith("#"):
                continue
            # Skip packages we handled manually
            if any(x in req for x in ["mmcv", "mmdet", "mmpretrain", "torch"]):
                continue
            
            print(f"Installing {req}...")
            try:
                install_package(req)
            except subprocess.CalledProcessError:
                print(f"Failed to install {req}. Trying to continue...")

    # Install App dependencies
    print("Installing app dependencies...")
    app_pkgs = ["fastapi", "uvicorn", "python-multipart", "openai", "pillow"]
    for pkg in app_pkgs:
        try:
            install_package(pkg)
        except:
            pass

    # 2. Download Models
    print("\n--- Downloading Models ---")
    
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

    print("\nSetup completed successfully!")

if __name__ == "__main__":
    main()
