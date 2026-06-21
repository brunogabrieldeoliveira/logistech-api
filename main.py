from fastapi import FastAPI, status, HTTPException
from schemas import PacoteCreate, PacoteResponse
from services import buscar_endereco_por_cep

app = FastAPI(
    title="LogistTech API", description="API for LogistTech services", version="1.0.0"
)

# Banco de dados simulado
banco_de_dados = []
contador_id = 1


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "API rodando com sucesso!"}


@app.post(
    "/pacotes/", response_model=PacoteResponse, status_code=status.HTTP_201_CREATED
)
async def criar_pacote(pacote: PacoteCreate):
    """
    Cria um novo pacote com os dados fornecidos.
    O ID é gerado automaticamente e o status inicial é "Aguardando envio".
    """
    global contador_id

    # Busca o endereço completo a partir do CEP fornecido
    endereco_completo = await buscar_endereco_por_cep(pacote.cep_destino)

    # Extrai os dados validados pelo Pydantic e adiciona os campos internos
    novo_pacote = {
        "id": contador_id,
        "status": "Aguardando envio",
        "endereco": endereco_completo,
        **pacote.model_dump()  # Converte o modelo Pydantic em um dicionário
    }

    banco_de_dados.append(novo_pacote)
    contador_id += 1

    return novo_pacote


@app.get("/pacotes/{pacote_id}", response_model=PacoteResponse)
def buscar_pacote(pacote_id: int):
    """
    Busca um pacote específico pelo ID.
    Retorna erro 404 se não existir.
    """
    for pacote in banco_de_dados:
        if pacote["id"] == pacote_id:
            return pacote

    # Se o loop terminar e não achar o ID, exibe um erro 404 padrão HTTP
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Pacote não encontrado."
    )
