from fastapi import FastAPI

app = FastAPI(title="API da Barbearia")


@app.get("/")
def inicio():
    return {"mensagem": "API funcionando"}