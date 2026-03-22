import requests
from bs4 import BeautifulSoup

def test_web_interface():
    """Test if the web interface is properly accessible"""
    url = "http://127.0.0.1:5000/"
    
    try:
        print("Testing web interface...")
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            print("✅ Web interface loaded successfully!")
            
            # Parse HTML to check if it's the garbage detection page
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Check for key elements
            title = soup.find('title')
            video = soup.find('video', {'id': 'video'})
            canvas = soup.find('canvas', {'id': 'canvas'})
            
            print(f"Page title: {title.text if title else 'Not found'}")
            print(f"Video element: {'✅ Found' if video else '❌ Missing'}")
            print(f"Canvas element: {'✅ Found' if canvas else '❌ Missing'}")
            
            if title and "Garbage Detection" in title.text:
                print("✅ Correct page loaded!")
            else:
                print("⚠️  Unexpected page content")
                
            print(f"\n🌐 Access the web interface at: {url}")
            print("📱 Allow camera access when prompted")
            print("🔍 The system will start detecting garbage automatically")
            
        else:
            print(f"❌ Web interface error: {response.status_code}")
            print(f"Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection error: {e}")
        print("Make sure the Flask app is running with: python simple_app.py")

def check_common_404_causes():
    """Check for common causes of 404 errors"""
    print(f"\n=== Common 404 Error Causes ===")
    
    wrong_urls = [
        "http://127.0.0.1:5000/detect",  # This should be POST, not GET
        "http://127.0.0.1:5000/api/detect",  # Wrong API path
        "http://127.0.0.1:5000/static/js/app.js",  # Missing static files
        "http://127.0.0.1:5000/favicon.ico",  # Missing favicon
    ]
    
    for url in wrong_urls:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 404:
                print(f"❌ {url} - 404 (Expected for this URL)")
            else:
                print(f"✅ {url} - {response.status_code}")
        except Exception as e:
            print(f"❌ {url} - Error: {e}")

if __name__ == "__main__":
    test_web_interface()
    check_common_404_causes()
    
    print(f"\n=== SOLUTION ===")
    print("If you're getting 404 errors:")
    print("1. Make sure you're accessing: http://127.0.0.1:5000/")
    print("2. Don't try to access /detect directly in browser (it's POST only)")
    print("3. The web interface handles all API calls automatically")
    print("4. Check browser console for JavaScript errors")
