import requests
import base64
import json

def test_api():
    """Test the garbage detection API"""
    
    # Test with a simple request (will use empty image data for testing)
    url = "http://127.0.0.1:5000/detect"
    
    # Create a minimal test image (1x1 pixel)
    test_image_data = "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAv/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8QAFQEBAQAAAAAAAAAAAAAAAAAAAAX/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwA/8A8A"
    
    headers = {
        "Content-Type": "application/json"
    }
    
    data = {
        "image": test_image_data
    }
    
    try:
        print("Testing API...")
        response = requests.post(url, json=data, headers=headers, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ API Working!")
            print(f"Status: {result.get('status', 'unknown')}")
            print(f"Detections: {result.get('detection_count', 0)}")
            print("API is ready for use!")
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")

if __name__ == "__main__":
    test_api()
