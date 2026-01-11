import requests
import subprocess
import time
import sys
import os

def test_backend_only():
    """Test backend features without frontend dependencies"""
    print("=" * 50)
    print("BACKEND FEATURE TESTING")
    print("=" * 50)
    
    # Start backend
    print("Starting backend server...")
    try:
        process = subprocess.Popen([sys.executable, "app.py"], 
                                 cwd="backend", 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE)
        time.sleep(3)
    except Exception as e:
        print(f"FAIL: Cannot start backend - {e}")
        return False
    
    BACKEND_URL = "http://localhost:5000"
    all_passed = True
    
    # Test cases with expected results
    tests = [
        ("Health Check", f"{BACKEND_URL}/health", "status"),
        ("Currencies List", f"{BACKEND_URL}/currencies", "list"),
        ("USD to INR Conversion", f"{BACKEND_URL}/convert?from=USD&to=INR&amount=100", "result"),
        ("PPP Analysis India", f"{BACKEND_URL}/ppp?amount=100&country=India", "purchasing_power"),
        ("Trend USD/INR", f"{BACKEND_URL}/trend?from=USD&to=INR", "trend"),
        ("Countries List", f"{BACKEND_URL}/countries", "list"),
        ("EUR to GBP Conversion", f"{BACKEND_URL}/convert?from=EUR&to=GBP&amount=50", "result"),
        ("PPP Analysis USA", f"{BACKEND_URL}/ppp?amount=200&country=USA", "purchasing_power")
    ]
    
    for test_name, url, expected_key in tests:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                
                # Validate response structure
                if expected_key == "list" and isinstance(data, list) and len(data) > 0:
                    print(f"PASS: {test_name} - {len(data)} items")
                elif expected_key in data:
                    if expected_key == "result":
                        print(f"PASS: {test_name} - {data['from']} {data['amount']} = {data['result']} {data['to']}")
                    elif expected_key == "purchasing_power":
                        pp = data['purchasing_power']
                        print(f"PASS: {test_name} - Movies: {pp['movie_tickets']}, Meals: {pp['restaurant_meals']}")
                    elif expected_key == "trend":
                        print(f"PASS: {test_name} - {data['trend']} {data.get('signal', '')} ({data['change_percent']}%)")
                    else:
                        print(f"PASS: {test_name}")
                else:
                    print(f"FAIL: {test_name} - Missing {expected_key}")
                    all_passed = False
            else:
                print(f"FAIL: {test_name} - HTTP {response.status_code}")
                all_passed = False
        except Exception as e:
            print(f"FAIL: {test_name} - {str(e)}")
            all_passed = False
    
    # Cleanup
    process.terminate()
    process.wait()
    
    # File structure check
    print("\nFILE STRUCTURE CHECK:")
    required_files = [
        "backend/app.py", "backend/requirements.txt",
        "frontend/app.py", "frontend/requirements.txt", "README.md"
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"PASS: {file_path}")
        else:
            print(f"FAIL: {file_path} missing")
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("SUCCESS: All backend features working!")
        print("✅ Currency conversion")
        print("✅ PPP analysis") 
        print("✅ Trend analysis")
        print("✅ File structure complete")
        print("\nREADY FOR DEPLOYMENT:")
        print("1. Push to GitHub")
        print("2. Deploy backend to Render/Railway")
        print("3. Deploy frontend to Streamlit Cloud")
    else:
        print("ISSUES FOUND: Fix failed tests")
    print("=" * 50)
    
    return all_passed

if __name__ == "__main__":
    test_backend_only()