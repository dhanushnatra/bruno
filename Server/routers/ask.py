from ollama import chat
from fastapi import APIRouter
from ..models.ask import Prompt,Answer

router = APIRouter()



@router.post("/ask")
def ask_ollama(prompt: Prompt) -> Answer:
    response = chat(model="bruno", messages=[{"role": "user", "content": prompt.question}], stream=False,)
    return Answer(answer=response.message.content)