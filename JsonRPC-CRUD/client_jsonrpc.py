
import requests
import json

url = "http://localhost:5000/jsonrpc"

payload = {
    "jsonrpc": "2.0",
    "method": "sumar",
    "params": [10, 20, 5],
    "id": 2
}
response = requests.post(url, json=payload)             


print("Respuesta del servidor:", response.json())

