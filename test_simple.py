import requests
import json

def test_health():
    try:
        response = requests.get("http://127.0.0.1:5000/health", timeout=5)
        print(f"Health check status: {response.status_code}")
        if response.status_code == 200:
            print(f"Response: {response.json()}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Connection error: {e}")

def test_detect():
    # Test with minimal data
    url = "http://127.0.0.1:5000/detect"
    headers = {"Content-Type": "application/json"}
    
    # Test 1: Missing image
    data = {}
    try:
        response = requests.post(url, json=data, headers=headers, timeout=5)
        print(f"Test 1 - Missing image: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Test 1 error: {e}")
    
    # Test 2: Invalid image data
    data = {"image": "invalid"}
    try:
        response = requests.post(url, json=data, headers=headers, timeout=5)
        print(f"Test 2 - Invalid image: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Test 2 error: {e}")
    
    # Test 3: Undefined image (simulating frontend issue)
    data = {"image": None}
    try:
        response = requests.post(url, json=data, headers=headers, timeout=5)
        print(f"Test 3 - None image: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Test 3 error: {e}")

if __name__ == "__main__":
    print("Testing Simple App...")
    test_health()
    test_detect()
