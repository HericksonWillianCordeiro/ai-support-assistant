import json

# carrega base de conhecimento
with open("data/faq.json", "r", encoding="utf-8") as f:
    FAQ = json.load(f)


def search_faq(question: str):
    question = question.lower()

    if "senha" in question:
        return FAQ.get("reset senha")

    if "boleto" in question:
        return FAQ.get("boleto")

    if "login" in question:
        return FAQ.get("login")

    return "Não encontrei resposta na base."