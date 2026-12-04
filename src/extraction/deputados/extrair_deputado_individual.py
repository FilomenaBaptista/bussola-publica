import requests
import json
from pathlib import Path

# ID do deputado
id_deputado = 204379

# Endpoint
url = f"https://dadosabertos.camara.leg.br/api/v2/deputados/{id_deputado}"

# Headers
headers = {
    "Accept": "application/json"
}

# Diretório Raw para os dados individuais
pasta_raw = Path("data/raw/deputados_individuais")

pasta_raw.mkdir(parents=True, exist_ok=True)

# Fazer requisição
response = requests.get(
    url,
    headers=headers,
    timeout=30
)

print("Status HTTP:", response.status_code)

if response.status_code == 200:

    dados = response.json()

    # Caminho do ficheiro
    ficheiro = pasta_raw / f"{id_deputado}.json"

    # Guardar resposta original
    with ficheiro.open("w", encoding="utf-8") as f:

        json.dump(
            dados,
            f,
            ensure_ascii=False,
            indent=4
        )

    print("Deputado extraído com sucesso!")
    print("Ficheiro:", ficheiro)

else:

    print("Erro na extração:", response.status_code)
    print(response.text)