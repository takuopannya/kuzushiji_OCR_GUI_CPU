import sys
import shutil
import subprocess
from pathlib import Path

# Setup paths
BASE_DIR = Path("d:/2023MyDocument/antigravity output/kuzushi_OCR")
NDL_DIR = BASE_DIR / "ndlkotenocr_cli"
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "outputs"

# Create a dummy image with Japanese name if not exists
# We'll just copy an existing image
src_image = UPLOAD_DIR / "test_image.jpg" # Assuming this exists
if not src_image.exists():
    # Try to find any jpg
    jpgs = list(UPLOAD_DIR.glob("*.jpg"))
    if jpgs:
        src_image = jpgs[0]
    else:
        print("No source image found")
        sys.exit(1)

test_name = "test_ascii_001"
input_root = UPLOAD_DIR / "temp_input" / test_name
if input_root.exists():
    shutil.rmtree(input_root)
input_root.mkdir(parents=True, exist_ok=True)
img_dir = input_root / "img"
img_dir.mkdir(parents=True, exist_ok=True)
# Copy as safe name
shutil.copy(src_image, img_dir / "image.jpg")

output_root = OUTPUT_DIR / test_name
if output_root.exists():
    shutil.rmtree(output_root)

config_file = NDL_DIR / "config_cuda.yml"

cmd = [
    sys.executable,
    str(NDL_DIR / "main.py"),
    "infer",
    str(input_root),
    str(output_root),
    "-s", "s",
    "-a",
    "-c", str(config_file)
]

print(f"Running command: {' '.join(cmd)}")

result = subprocess.run(
    cmd,
    cwd=str(NDL_DIR),
    capture_output=True
)

print("Return code:", result.returncode)
try:
    print("Stdout:", result.stdout.decode('cp932'))
except:
    print("Stdout (utf8):", result.stdout.decode('utf-8', errors='replace'))

try:
    print("Stderr:", result.stderr.decode('cp932'))
except:
    print("Stderr (utf8):", result.stderr.decode('utf-8', errors='replace'))

# Check output
print("Checking output directory:")
if output_root.exists():
    for p in output_root.rglob("*"):
        print(p)
else:
    print("Output root does not exist")
