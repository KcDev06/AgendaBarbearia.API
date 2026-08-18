from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class NovoServico(BaseModel):
    nome: str
    preco: float


servicos = [
    {
        "id": 1,
        "nome": "Corte de cria",
        "preco": 40.0
    },
    {
        "id": 2,
        "nome": "Barba de cria",
        "preco": 25.0
    },
    {
        "id": 3,
        "nome": "Corte e barba de cria",
        "preco": 60.0
    }
]


@app.get("/")
def inicio():
    return {"mensagem": "Minha API esta funcionando"}


@app.get("/servicos")
def listar_servicos():
    return servicos


@app.get("/servicos/{servico_id}")
def buscar_servico(servico_id: int):
    for servico in servicos:
        if servico["id"] == servico_id:
            return servico

    raise HTTPException(
        status_code=404,
        detail="Serviço não encontrado"
    )

@app.post("/servicos", status_code=201)
def cadastrar_servico(novo_servico: NovoServico):
    novo_id = len(servicos) + 1

    servico = {
        "id": novo_id,
        "nome": novo_servico.nome,
        "preco": novo_servico.preco
    }

    servicos.append(servico)

    return servico

@app.put("/servicos/{servico_id}")
def atualizar_servico(servico_id: int, novos_dados: NovoServico):
    for servico in servicos:
        if servico["id"] == servico_id:
            servico["nome"] = novos_dados.nome
            servico["preco"] = novos_dados.preco

            return servico

    raise HTTPException(
        status_code=404,
        detail="Serviço não encontrado"
    )