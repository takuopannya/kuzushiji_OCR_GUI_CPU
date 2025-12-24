import json
import sys
from pathlib import Path

file_path = r"D:\2023MyDocument\antigravity output\kuzushi_OCR\outputs\0003_0000\0003_0000\json\0003_0000.json"

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    print("Successfully read with utf-8")
except Exception as e:
    print(f"utf-8 failed: {e}")
    try:
        with open(file_path, 'r', encoding='cp932') as f:
            data = json.load(f)
        print("Successfully read with cp932")
    except Exception as e2:
        print(f"cp932 failed: {e2}")
        sys.exit(1)

print("Keys:", data.keys())
if 'contents' in data:
    print("First item in contents:", data['contents'][0] if len(data['contents']) > 0 else "Empty contents")
else:
    print("'contents' key not found")
