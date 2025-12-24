
import torch
import mmcv
from mmcv.ops import nms
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"MMCV version: {mmcv.__version__}")
try:
    from mmcv.utils import get_git_hash
    from mmcv import _ext
    print("MMCV _ext module found.")
except ImportError:
    print("MMCV _ext module NOT found.")

try:
    print(f"MMCV compiled with CUDA: {mmcv.check_ops_exist()}")
except:
    print("Could not check ops existence via check_ops_exist")

print(f"CUDA_HOME: {mmcv.utils.env.get_build_config().get('CUDA_HOME')}")
