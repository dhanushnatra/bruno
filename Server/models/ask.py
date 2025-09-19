from pydantic import BaseModel

class Prompt(BaseModel):
    question: str

class Answer(BaseModel):
    answer: str