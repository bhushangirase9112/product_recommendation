from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Any
from llm_and_tool import generate_response
import json
from fastapi.middleware.cors import CORSMiddleware




app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or specify ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():    
    return {"Hello": "World"}

class Chat(BaseModel):
    user_query: str
    user_id: str

@app.post("/chat")
async def chat_endpoint(request: Chat):
    user_query = request.user_query
    user_id = request.user_id
    
    result = generate_response(user_query, user_id)
    response = json.loads(result)
    print("---------------------------------------------------")
    print("Response generated:", response)
    return response