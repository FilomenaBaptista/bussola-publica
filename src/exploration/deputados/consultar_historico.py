import requests
import json

url = "https://dadosabertos.camara.leg.br/api/v2/deputados/204566/historico"

headers = {
    "Accept": "application/json"
}

resposta = requests.get(
    url,
    headers=headers,
    timeout=30
)

print("Código HTTP:", resposta.status_code)

if resposta.status_code == 200:

    dados = resposta.json()

    print("\nHISTÓRICO DO DEPUTADO 204566:")
    print(json.dumps(
        dados,
        indent=4,
        ensure_ascii=False
    ))

else:
    print("Erro na consulta:")
    print(resposta.text)