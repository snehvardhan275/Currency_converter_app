import requests
import subprocess
import time
import sys
import os

def start_backend():
    """Start backend server"""
    print("Starting backend server...")
    try:
        process = subprocess.Popen([sys.executable, "app.py"], 
                                 cwd="backend", 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE)
        time.sleep(3)  # Wait for server to start
        return process
    except Exception as e:
        print(f"Failed to start backend: {e}")
        return None

def test_backend_features():
    """Test all backend API endpoints"""
    BACKEND_URL = "http://localhost:5000"
    results = {"passed": 0, "failed": 0, "tests": []}
    
    tests = [
        ("Health Check", f"{BACKEND_URL}/health", None),
        ("Get Currencies", f"{BACKEND_URL}/currencies", None),
        ("Currency Conversion", f"{BACKEND_URL}/convert?from=USD&to=INR&amount=100", None),
        ("PPP Analysis", f"{BACKEND_URL}/ppp?amount=100&country=India", None),
        ("Trend Analysis", f"{BACKEND_URL}/trend?from=USD&to=INR", None),
        ("Countries List", f"{BACKEND_URL}/countries", None)
    ]
    
    for test_name, url, expected in tests:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                
                # Specific validations
                if "health" in url:
                    assert "status" in data and data["status"] == "healthy"
                elif "currencies" in url:
                    assert isinstance(data, list) and len(data) > 0
                elif "convert" in url:
                    assert "result" in data and "from" in data and "to" in data
                elif "ppp" in url:
                    assert "purchasing_power" in data and "country" in data
                elif "trend" in url:
                    assert "trend" in data and "signal" in data
                elif "countries" in url:
                    assert isinstance(data, list) and "India" in data
                
                results["passed"] += 1
                results["tests"].append(f"PASS: {test_name}")
                print(f"PASS: {test_name}")
            else:
                results["failed"] += 1
                results["tests"].append(f"FAIL: {test_name} - Status {response.status_code}")
                print(f"FAIL: {test_name} - Status {response.status_code}")
        except Exception as e:
            results["failed"] += 1
            results["tests"].append(f"FAIL: {test_name} - {str(e)}")
            print(f"FAIL: {test_name} - {str(e)}")
    
    return results

def test_frontend_dependencies():
    """Test frontend dependencies"""
    print("\nTesting frontend dependencies...")
    try:
        # Check if streamlit and requests are available
        import streamlit
        import requests
        print("PASS: Frontend dependencies installed")
        return True
    except ImportError as e:
        print(f"FAIL: Frontend dependencies missing - {e}")
        return False

def install_frontend_deps():
    """Install frontend dependencies"""
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      cwd="frontend", check=True, capture_output=True)
        print("Frontend dependencies installed")
        return True
    except:
        print("Failed to install frontend dependencies")
        return False

def main():
    print("=" * 50)
    print("AUTOMATED FEATURE TESTING")
    print("=" * 50)
    
    # Test 1: Backend Features
    print("\n1. BACKEND TESTING")
    print("-" * 20)
    
    backend_process = start_backend()
    if not backend_process:
        print("CRITICAL: Cannot start backend server")
        return
    
    try:
        # Wait a bit more for server to be ready
        time.sleep(2)
        results = test_backend_features()
        
        print(f"\nBackend Results: {results['passed']} PASSED, {results['failed']} FAILED")
        
        if results["failed"] > 0:
            print("BACKEND ISSUES FOUND:")
            for test in results["tests"]:
                if "FAIL" in test:
                    print(f"  - {test}")
    
    finally:
        # Clean up backend process
        backend_process.terminate()
        backend_process.wait()
    
    # Test 2: Frontend Dependencies
    print("\n2. FRONTEND TESTING")
    print("-" * 20)
    
    if not test_frontend_dependencies():
        print("Installing frontend dependencies...")
        if install_frontend_deps():
            test_frontend_dependencies()
    
    # Test 3: File Structure
    print("\n3. FILE STRUCTURE")
    print("-" * 20)
    
    required_files = [
        "backend/app.py",
        "backend/requirements.txt", 
        "frontend/app.py",
        "frontend/requirements.txt",
        "README.md"
    ]
    
    structure_ok = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"PASS: {file_path} exists")
        else:
            print(f"FAIL: {file_path} missing")
            structure_ok = False
    
    # Final Summary
    print("\n" + "=" * 50)
    print("FINAL SUMMARY")
    print("=" * 50)
    
    if results["failed"] == 0 and structure_ok:
        print("SUCCESS: All features working correctly!")
        print("Ready for GitHub deployment")
        print("\nNext steps:")
        print("1. git add .")
        print("2. git commit -m 'Currency converter ready'")
        print("3. git push origin main")
        print("4. Deploy backend to Render/Railway")
        print("5. Deploy frontend to Streamlit Cloud")
    else:
        print("ISSUES FOUND: Fix the failed tests before deployment")
    
    print("=" * 50)

if __name__ == "__main__":
    main()