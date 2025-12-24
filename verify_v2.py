import sys
import torch
print(f"Python: {sys.version}")
print(f"Torch: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"CUDA device: {torch.cuda.get_device_name(0)}")

try:
    import mmcv
    print(f"MMCV: {mmcv.__version__}")
    from mmcv.ops import nms
    print("MMCV CUDA ops available (checked nms import)")
except ImportError as e:
    print(f"MMCV import failed: {e}")
except Exception as e:
    print(f"MMCV check failed: {e}")

try:
    import mmdet
    print(f"MMDet: {mmdet.__version__}")
except ImportError as e:
    print(f"MMDet import failed: {e}")

try:
    import fastapi
    import uvicorn
    import transformers
    print("FastAPI, Uvicorn, Transformers imported successfully")
except ImportError as e:
    print(f"Other dependencies failed: {e}")
