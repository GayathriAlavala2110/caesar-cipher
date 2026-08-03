import requests
from bs4 import BeautifulSoup

url = input("Enter website URL: ")

try:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    print("\n--- Login Page Analysis ---")

    if url.startswith("https://"):
        print("✅ Website uses HTTPS")
    else:
        print("❌ Website is not using HTTPS")

    if soup.find("form"):
        print("✅ Login form found")
    else:
        print("❌ Login form not found")

    if soup.find("input", {"type": "password"}):
        print("✅ Password field found")
    else:
        print("❌ Password field not found")

except Exception as e:
    print("Error:", e)