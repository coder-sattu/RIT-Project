import requests

def check_all_routes():
    base_url = "http://127.0.0.1:5000"
    
    routes_to_check = [
        ("/", "Home page"),
        ("/health", "Health check"),
        ("/detect", "Detection endpoint - GET"),
        ("/nonexistent", "Non-existent page (should 404)")
    ]
    
    print("=== Checking All Routes ===")
    
    for route, description in routes_to_check:
        try:
            response = requests.get(base_url + route, timeout=5)
            status = "✅" if response.status_code in [200, 405] else "❌"
            print(f"{status} {route} - {response.status_code} - {description}")
            
            if response.status_code == 404:
                print(f"   Expected 404 for non-existent route")
            elif response.status_code == 200:
                if route == "/":
                    print(f"   Home page loaded")
                elif route == "/health":
                    print(f"   Health check: {response.json()}")
                    
        except Exception as e:
            print(f"❌ {route} - Connection error: {e}")
    
    # Test POST to detect endpoint
    print(f"\n=== Testing POST to /detect ===")
    try:
        response = requests.post(base_url + "/detect", 
                               json={"image": "test"}, 
                               headers={"Content-Type": "application/json"},
                               timeout=5)
        status = "✅" if response.status_code in [200, 400] else "❌"
        print(f"{status} POST /detect - {response.status_code}")
        if response.status_code == 400:
            print(f"   Expected 400 for invalid image data: {response.json()}")
    except Exception as e:
        print(f"❌ POST /detect - Error: {e}")

def check_browser_urls():
    """Check URLs that browser might be trying to access"""
    print(f"\n=== Common Browser URLs ===")
    
    urls = [
        "http://127.0.0.1:5000",
        "http://localhost:5000", 
        "http://127.0.0.1:5000/",
        "http://localhost:5000/",
    ]
    
    for url in urls:
        try:
            response = requests.get(url, timeout=5)
            status = "✅" if response.status_code == 200 else "❌"
            print(f"{status} {url} - {response.status_code}")
        except Exception as e:
            print(f"❌ {url} - Error: {e}")

if __name__ == "__main__":
    check_all_routes()
    check_browser_urls()
    print(f"\n=== Summary ===")
    print("If you see 404 errors, make sure you're accessing:")
    print("• http://127.0.0.1:5000/ (for the web interface)")
    print("• http://127.0.0.1:5000/health (for health check)")
    print("• POST to http://127.0.0.1:5000/detect (for detection API)")
