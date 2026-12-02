import requests

url = "https://dummyjson.com/products/1"

response = requests.get(url, timeout=30)

print("Status: ", response.status_code)

print("Response headers: ", response.headers)

print("Response body: ", response.text)