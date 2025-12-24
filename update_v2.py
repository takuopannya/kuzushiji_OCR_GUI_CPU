from pathlib import Path

v2_app_path = Path("../kuzushi_OCR_v2/app.py")
if not v2_app_path.exists():
    print(f"File not found: {v2_app_path}")
    exit(1)

content = v2_app_path.read_text(encoding="utf-8")
new_content = content.replace('config_file = NDL_DIR / "config.yml"', 'config_file = NDL_DIR / "config_cuda.yml"')

if content == new_content:
    print("No change needed or target string not found.")
else:
    v2_app_path.write_text(new_content, encoding="utf-8")
    print("Updated app.py in v2 to use config_cuda.yml")
