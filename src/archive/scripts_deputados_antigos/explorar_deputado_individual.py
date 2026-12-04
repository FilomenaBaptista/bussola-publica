import requests
import json

# ID do deputado
id_deputado = 204379

# Endpoint individual
url = f"https://dadosabertos.camara.leg.br/api/v2/deputados/{id_deputado}"

# Headers
headers = {
    "Accept": "application/json"
}

# Fazer a requisição
response = requests.get(
    url,
    headers=headers,
    timeout=30
)

print("Status HTTP:", response.status_code)

# Verificar se a requisição foi bem-sucedida
if response.status_code == 200:

    dados = response.json()["dados"]

    print("\nDADOS DO DEPUTADO")
    print("=" * 50)

    for campo, valor in dados.items():

        if isinstance(valor, dict):
            print(f"\n{campo}:")
            for subcampo, subvalor in valor.items():
                print(f"  {subcampo}: {subvalor}")

        elif isinstance(valor, list):
            print(f"\n{campo}:")
            for item in valor:
                print(" ", item)

        else:
            print(f"{campo}: {valor}")

else:
    print("Erro na consulta à API")
    print(response.text)