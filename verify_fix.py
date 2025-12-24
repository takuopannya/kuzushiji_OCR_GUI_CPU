import requests
import subprocess
import time
import sys
import os
import signal

def run_verification():
    print("Starting server...")
    # Start the server
    server_process = subprocess.Popen(
        [sys.executable, "app.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=os.getcwd()
    )
    
    try:
        # Wait for server to start
        print("Waiting for server to start...")
        time.sleep(5)
        
        # Prepare request
        url = "http://localhost:8000/api/ocr"
        files = {'file': open('uploads/0002_0000.jpg', 'rb')}
        
        print(f"Sending request to {url}...")
        try:
            response = requests.post(url, files=files, timeout=300) # 300s timeout
            
            print(f"Response status: {response.status_code}")
            if response.status_code == 200:
                print("Success! Response JSON:")
                # Print first 200 chars to avoid spam
                print(str(response.json())[:200] + "...")
            else:
                print("Failed!")
                print(response.text)
                
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            
    finally:
        print("Stopping server...")
        server_process.terminate()
        try:
            server_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server_process.kill()
            
        stdout, stderr = server_process.communicate()
        print("Server Stdout:", stdout.decode(errors='replace')[:2000])
        print("Server Stderr:", stderr.decode(errors='replace')[:2000])

if __name__ == "__main__":
    run_verification()
