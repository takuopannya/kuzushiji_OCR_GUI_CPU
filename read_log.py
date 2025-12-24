import sys

log_path = r"d:/2023MyDocument/antigravity output/kuzushi_OCR/app.log"

try:
    with open(log_path, 'r', encoding='cp932') as f:
        lines = f.readlines()
except UnicodeDecodeError:
    try:
        with open(log_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Failed to read log: {e}")
        sys.exit(1)

# Print the last 100 lines
for line in lines[-100:]:
    print(line.strip())
