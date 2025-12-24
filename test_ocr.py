import requests
import sys

def test_ocr():
    url = "http://localhost:8000/api/ocr"
    # Create a dummy image if needed or use an existing one.
    # Let's create a simple dummy image using pillow
    from PIL import Image
    img = Image.new('RGB', (100, 100), color = 'white')
    img.save('test_image.jpg')

    files = {'file': open('test_image.jpg', 'rb')}
    try:
        response = requests.post(url, files=files)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    test_ocr()
