from fastapi import FastAPI
from pydantic import BaseModel
from app.chat import search_faq

app = FastAPI(title="AI Support Assistant")

class Message(BaseModel):
    message: str


@app.post("/chat")
def chat(msg: Message):
    answer = search_faq(msg.message)

    if answer:
        return {"response": answer}

    return {
        "response": "Não encontrei essa resposta na base. Tente reformular sua pergunta."
    }