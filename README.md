# LogisTech API 📦

Um microsserviço RESTful robusto para rastreamento e gestão de encomendas, construído com foco em alta performance e boas práticas de Engenharia de Software.

## 🚀 Tecnologias Utilizadas

* **Python 3.11**
* **FastAPI:** Framework web moderno e de alta performance.
* **Pydantic (V2):** Validação estrita de dados e tipagem.
* **Docker & Docker Compose:** Containerização e infraestrutura como código.
* **Pytest:** Cobertura de testes unitários e de integração (TDD).
* **HTTPX:** Requisições assíncronas para consumo de APIs externas.

## 🧠 Arquitetura e Decisões Técnicas

Este projeto foi desenvolvido simulando um ambiente corporativo real:
- **Integração Assíncrona:** A API consome o serviço público do ViaCEP de forma não-bloqueante para enriquecer os dados de entrega.
- **Isolamento de Estado em Testes:** Uso de *Fixtures* e *Mocking* (`unittest.mock`) para garantir que a suíte de testes seja determinística, rápida e não dependa de internet ou serviços de terceiros.
- **Tratamento de Exceções:** Retornos padronizados para erros de validação (422 Unprocessable Entity) e recursos não encontrados (404 Not Found).

## ⚙️ Como Executar o Projeto

Como o projeto está 100% containerizado, você não precisa instalar o Python ou configurar ambientes virtuais na sua máquina.

1. Clone este repositório:
   ```bash
   git clone [https://github.com/seu-usuario/logistech-api.git](https://github.com/seu-usuario/logistech-api.git)
   cd logistech-api

```

2. Suba o contêiner usando o Docker Compose:
```bash
docker-compose up --build

```


3. Acesse a documentação interativa (Swagger) gerada automaticamente:
👉 **http://127.0.0.1:8000/docs**

## 🧪 Como Rodar os Testes

Para executar a suíte completa de testes de unidade e integração dentro do ambiente isolado:

```bash
docker-compose exec api pytest -v

```