import requests
import json

# Test backend locally
BACKEND_URL = "http://localhost:5000"

def test_backend():
    print("Testing Currency Converter Backend")
    print("=" * 40)
    
    # Test health
    try:
        r = requests.get(f"{BACKEND_URL}/health")
        print(f"OK Health: {r.json()}")
    except:
        print("ERROR Backend not running")
        return
    
    # Test currencies
    r = requests.get(f"{BACKEND_URL}/currencies")
    currencies = r.json()
    print(f"OK Currencies ({len(currencies)}): {currencies}")
    
    # Test conversion
    r = requests.get(f"{BACKEND_URL}/convert?from=USD&to=INR&amount=100")
    conversion = r.json()
    print(f"OK Conversion: {conversion}")
    
    # Test PPP
    r = requests.get(f"{BACKEND_URL}/ppp?amount=100&country=India")
    ppp = r.json()
    print(f"OK PPP: {ppp['purchasing_power']}")
    
    # Test trend
    r = requests.get(f"{BACKEND_URL}/trend?from=USD&to=INR")
    trend = r.json()
    print(f"OK Trend: {trend['trend']} {trend['signal']}")
    
    print("\nAll features working!")

if __name__ == "__main__":
    test_backend()