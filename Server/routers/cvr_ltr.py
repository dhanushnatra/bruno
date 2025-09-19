from fastapi import APIRouter
from ollama import chat
from ..models.ask import Prompt,Answer


router = APIRouter(prefix="/gen")


@router.post("/coverltr")
def enhance_prompt(prompt: Prompt) -> Answer:
    response = chat(model="enhancer", messages=[{"role": "user", "content": prompt.question}], stream=False,)
    return Answer(answer=response.message.content)