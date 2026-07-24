from pydantic import BaseModel


class Task(BaseModel):
    tool: str
    action: str