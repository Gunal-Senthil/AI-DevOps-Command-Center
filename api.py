from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from agents.coordinator import Coordinator

app = FastAPI(title="AI DevOps Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

coordinator = Coordinator()


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "AI DevOps Agent API is running"
    }


@app.post("/ask")
def ask(data: Question):
    try:
        result = coordinator.run(data.question)
        return {
            "success": True,
            "data": result
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }