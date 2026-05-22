import uvicorn 
import requests 
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from ollama import AsyncClient

import json
import asyncio

app = FastAPI()

client = AsyncClient(host='http://127.0.0.1:11434')

memory_store = {}

SYSTEM_ROLE = {
    "role": "system",
    "content": """
You are RoboCore AI.

Specialized in:
- Robotics
- Embedded systems
- AI
- Navigation
- Linux
"""
}

class ChatRequest(BaseModel):
    user_id: str
    message: str


@app.post("/chat")
async def chat_endpoint(data: ChatRequest):

    user_id = data.user_id
    sensory_data = requests.get("http://0.0.0.0:8095/get_totalsense").json()
    if user_id not in memory_store:
        memory_store[user_id] = [SYSTEM_ROLE]
     
    memory_store[user_id].append({
        "role": "user",
        "content": (
            f"Here is the latest object detection sensory data in JSON: {json.dumps(sensory_data)}. "
            "Explain in plain language what the system can see right now based on this data. Do not answer in JSON format."
        )
    })

    async def token_generator():

        full_response = ""

        stream = await client.chat(
            model="tinyllama",
            messages=memory_store[user_id],
            stream=True
        )

        async for chunk in stream:

            token = chunk["message"]["content"]

            full_response += token

            yield token

        memory_store[user_id].append({
            "role": "assistant",
            "content": full_response
        })

    return StreamingResponse(
        token_generator(),
        media_type="text/plain"
    )
if __name__ == "__main__":
        uvicorn.run("robotic_brain:app",host="0.0.0.0",port=9058)
