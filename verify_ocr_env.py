import sys
import os

print("Testing imports...")
try:
    import torch
    print(f"torch: {torch.__version__}")
    import mmcv
    print(f"mmcv: {mmcv.__version__}")
    import mmdet
    print(f"mmdet: {mmdet.__version__}")
    import mmpretrain
    print(f"mmpretrain: {mmpretrain.__version__}")
    print("All imports successful!")
except ImportError as e:
    print(f"Import failed: {e}")
    sys.exit(1)
except Exception as e:
    print(f"An error occurred: {e}")
    sys.exit(1)
