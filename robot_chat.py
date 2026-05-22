import requests

payload = {
    "user_id": "robot_001",
    "message": "Did you see any abory from JSON data provided"
}

response = requests.post(
    "http://127.0.0.1:9058/chat",
    json=payload,
    stream=True
)

for chunk in response.iter_content(chunk_size=None):
    if chunk:
        print(chunk.decode(), end="", flush=True)
