import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
import main

client = TestClient(main.app)


# Limpa o banco de dados simulado antes de cada teste
@pytest.fixture(autouse=True)
def limpar_banco_de_dados():
    """
    Limpa o banco de dados simulado e reseta o contador de ID.
    """
    main.banco_de_dados.clear()
    main.contador_id = 1
    yield


# Testando o endpoint de health check
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "message": "API rodando com sucesso!"}


# Testando a criação de um pacote com dados válidos (mock)
@patch("main.buscar_endereco_por_cep")
def test_criar_pacote(mock_buscar_endereco):
    """
    Teste para criar um pacote com dados válidos,
    utilizando mock para a função de busca de endereço.
    """
    mock_buscar_endereco.return_value = "Rua Simulada, Bairro Falso - Cidade/RS"

    pacote_data = {
        "destinatario": "João Silva",
        "cep_destino": "95611-014",
        "peso_kg": 2.5,
        "dimensoes": "30x20x10",
    }

    # Act
    response = client.post("/pacotes/", json=pacote_data)

    # Assert
    assert response.status_code == 201
    resposta_json = response.json()

    #print(resposta_json)  # Imprime a resposta para depuração

    # Validando os campos da resposta
    assert resposta_json["id"] == 1
    assert resposta_json["status"] == "Aguardando envio"
    assert resposta_json["endereco"] == "Rua Simulada, Bairro Falso - Cidade/RS"
    assert resposta_json["destinatario"] == "João Silva"
    assert resposta_json["cep_destino"] == "95611-014"
    assert resposta_json["peso_kg"] == 2.5
    assert resposta_json["dimensoes"] == "30x20x10"


# Testando a busca de um pacote
def test_buscar_pacote():
    """
    Testa o endpoint GET de um pacote específico
    """

    pacote_falso = {
        "id": 1,
        "status": "Aguardando envio",
        "endereco": "Endereço inserido diretamente",
        "destinatario": "Maria Oliveira",
        "cep_destino": "95611-014",
        "peso_kg": 1.0,
        "dimensoes": "20x10x5",
    }
    main.banco_de_dados.append(pacote_falso)

    # Act
    response = client.get("/pacotes/1")

    print(pacote_falso, response.json())  # Imprime o pacote falso e a resposta para depuração

    # Assert
    assert response.status_code == 200
    assert response.json() == pacote_falso

def test_buscar_pacote_inexistente():
    """
    Garante que a API retorna erro 404 ao buscar um ID que não está no banco.
    """
    # Act: Tentamos buscar um ID absurdo
    response = client.get("/pacotes/999")

    # Assert: Validamos se o FastAPI barrou com o status correto
    assert response.status_code == 404
    
    # Assert: Validamos se a mensagem de erro é exatamente a que programamos
    assert response.json() == {"detail": "Pacote não encontrado."}


def test_criar_pacote_dados_invalidos():
    """
    Garante que o Pydantic bloqueia dados que ferem as regras de negócio.
    """
    # Arrange: Montamos um pacote com peso negativo e nome curto (invalido)
    pacote_invalido = {
        "destinatario": "Zé",  # Inválido: mínimo de 3 caracteres
        "cep_destino": "95611-014",
        "peso_kg": -5.0,       # Inválido: deve ser maior que 0
        "dimensoes": "30x20x10"
    }

    # Act
    response = client.post("/pacotes/", json=pacote_invalido)

    # Assert
    assert response.status_code == 422
    
    # Podemos validar se a palavra 'peso_kg' aparece na resposta de erro do Pydantic
    erros = response.json()["detail"]
    campos_com_erro = [erro["loc"][-1] for erro in erros]
    
    assert "peso_kg" in campos_com_erro
    assert "destinatario" in campos_com_erro