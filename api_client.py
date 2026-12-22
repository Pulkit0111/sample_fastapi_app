import requests

response = requests.get("http://127.0.0.1:8000/users", timeout=10)

print(response.json())