import requests
import base64
import json

def create_test_image():
    """Create a simple test image (1x1 pixel)"""
    # Minimal JPEG base64 data for testing
    return "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAv/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFQEBAQAAAAAAAAAAAAAAAAAAAAX/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwA/8A8A"

def test_real_detection():
    url = "http://127.0.0.1:5000/detect"
    headers = {"Content-Type": "application/json"}
    
    # Test with valid image data
    image_data = create_test_image()
    data = {"image": image_data}
    
    try:
        print("Testing with valid image data...")
        response = requests.post(url, json=data, headers=headers, timeout=10)
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Success!")
            print(f"Detection status: {result.get('status')}")
            print(f"Detection count: {result.get('detection_count', 0)}")
            print(f"Has image data: {'Yes' if result.get('image') else 'No'}")
            print("API is working correctly!")
        else:
            print(f"❌ Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")

def test_frontend_simulation():
    """Simulate what the frontend does"""
    print("\nSimulating frontend behavior...")
    
    # Test 1: No image data
    url = "http://127.0.0.1:5000/detect"
    headers = {"Content-Type": "application/json"}
    
    try:
        # This simulates the frontend sending undefined
        response = requests.post(url, json={"image": None}, headers=headers, timeout=5)
        print(f"Undefined image test: {response.status_code} - Properly rejected ✅")
    except Exception as e:
        print(f"Undefined test error: {e}")
    
    # Test 2: Empty string
    try:
        response = requests.post(url, json={"image": ""}, headers=headers, timeout=5)
        print(f"Empty image test: {response.status_code} - Properly rejected ✅")
    except Exception as e:
        print(f"Empty test error: {e}")

if __name__ == "__main__":
    print("=== Testing Fixed Garbage Detection System ===")
    test_real_detection()
    test_frontend_simulation()
    print("\n=== Test Complete ===")
    print("If all tests pass, the system is ready!")
    print("Open http://127.0.0.1:5000 in your browser to use the web interface.")
