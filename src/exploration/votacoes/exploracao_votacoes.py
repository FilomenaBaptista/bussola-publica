import requests
from collections import Counter

# Endpoint da API
url = "https://dadosabertos.camara.leg.br/api/v2/votacoes"

# Consultar 10 votações
resposta = requests.get(
    url,
    params={"itens": 10}
)

# Verificar o status da requisição
print("Status:", resposta.status_code)

# Converter resposta JSON
dados = resposta.json()

# Extrair lista de votações
votacoes = dados["dados"]

print("Quantidade de votações:", len(votacoes))
print()

# Percorrer as votações
for votacao in votacoes:

    print("ID:", votacao["id"])
    print("Data:", votacao["data"])
    print("Descrição:", votacao["descricao"])
    print("-" * 60)