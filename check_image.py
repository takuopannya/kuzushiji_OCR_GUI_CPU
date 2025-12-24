from PIL import Image
import sys

try:
    img = Image.open("test_image.jpg")
    print(f"Format: {img.format}")
    print(f"Size: {img.size}")
    print(f"Mode: {img.mode}")
    img.verify()
    print("Image is valid.")
except Exception as e:
    print(f"Invalid image: {e}")
