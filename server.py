from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agents.coordinator import Coordinator

app = FastAPI()

coordinator = Coordinator()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(request: Question):
    response = coordinator.run(request.question)
    return {
        "success": True,
        "data": response
    }
