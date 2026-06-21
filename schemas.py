from pydantic import BaseModel, Field 
from typing import Optional

# Esquema para criar novo item
class PacoteCreate(BaseModel):
    destinatario: str = Field(..., title="Nome do Destinatário", min_length=3)
    cep_destino: str = Field(..., title="CEP de Destino", max_length=9)
    peso_kg: float = Field(..., title="Peso do Pacote em kg", gt=0)
    dimensoes: str = Field(..., title="Dimensões (Ex: 30x20x10)")

# Esquema para resposta da API
class PacoteResponse(BaseModel):
    id: int 
    status: str
    endereco: Optional[str] = None
    destinatario: str
    cep_destino: str
    peso_kg: float
    dimensoes: str

