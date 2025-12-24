import sys
import os
from pathlib import Path

# Add ndlkotenocr_cli to sys.path
BASE_DIR = Path(__file__).parent
NDL_DIR = BASE_DIR / "ndlkotenocr_cli"
sys.path.insert(0, str(NDL_DIR))

def verify_environment():
    print("Verifying environment...")
    
    # Check if ndlkotenocr_cli directory exists
    if not NDL_DIR.exists():
        print(f"ERROR: ndlkotenocr_cli directory not found at {NDL_DIR}")
        return False
        
    # Try importing OcrInferencer
    try:
        from cli.core import OcrInferencer
        print("SUCCESS: Successfully imported OcrInferencer")
    except ImportError as e:
        print(f"ERROR: Failed to import OcrInferencer: {e}")
        return False
    except Exception as e:
        print(f"ERROR: Unexpected error importing OcrInferencer: {e}")
        return False
        
    # Check config.yml
    config_file = NDL_DIR / "config.yml"
    if not config_file.exists():
        print(f"ERROR: config.yml not found at {config_file}")
        return False
    print("SUCCESS: config.yml found")
    
    return True

if __name__ == "__main__":
    if verify_environment():
        print("Environment verification PASSED")
        sys.exit(0)
    else:
        print("Environment verification FAILED")
        sys.exit(1)
