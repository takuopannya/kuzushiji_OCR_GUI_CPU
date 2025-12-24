import requests
import time
import sys

def test_ocr():
    url = "http://localhost:8000/api/ocr"
    files = {'file': open('test_image.jpg', 'rb')}
    
    print("Sending OCR request...")
    try:
        start_time = time.time()
        response = requests.post(url, files=files)
        end_time = time.time()
        
        print(f"Status Code: {response.status_code}")
        print(f"Time taken: {end_time - start_time:.2f}s")
        
        if response.status_code == 200:
            print("Response JSON:")
            print(response.json())
        else:
            print("Error Response:")
            print(response.text)
            
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    # Wait for server to start
    print("Waiting for server to be ready...")
    for i in range(10):
        try:
            requests.get("http://localhost:8000/")
            print("Server is ready!")
            break
        except:
            time.sleep(1)
    else:
        print("Server failed to start within 10 seconds")
        sys.exit(1)
        
    test_ocr()
