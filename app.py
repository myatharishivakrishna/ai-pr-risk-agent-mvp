import requests

def fetch_data():
    response = requests.get("https://api.example.com/data")  # ❌ no timeout
    return response.json()
