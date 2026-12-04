
import requests
import json

deputado_id = 138286

url = (
    f"https://dadosabertos.camara.leg.br/api/v2/"
    f"deputados/{deputado_id}/historico"
)

resposta = requests.get(
    url,
    headers={"Accept": "application/json"},
    timeout=30
)

print("Estado HTTP:", resposta.status_code)

resposta.raise_for_status()

dados = resposta.json()

print("\nESTRUTURA DO HISTÓRICO")
print(json.dumps(
    dados,
    ensure_ascii=False,
    indent=4
))
