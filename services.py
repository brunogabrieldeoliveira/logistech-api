import httpx


async def buscar_endereco_por_cep(cep: str) -> str:
    """
    Consulta a API do ViaCEP de forma assíncrona para obter o endereço completo a partir do CEP.
    """
    # Remover caracteres não numéricos do CEP
    cep_limpo = cep.replace("-", "").replace(".", "")
    url = f"https://viacep.com.br/ws/{cep_limpo}/json/"

    # Abrindo uma sessão HTTP assíncrona
    async with httpx.AsyncClient() as client:
        response = await client.get(url)

        if response.status_code == 200:
            dados = response.json()

            # Verificar se a resposta contém um erro (CEP não encontrado)
            if "erro" not in dados:
                return f"{dados.get('logradouro')}, {dados.get('bairro')} - {dados.get('localidade')}/{dados.get('uf')}"

    return "Endereço não encontrado para o CEP fornecido."
