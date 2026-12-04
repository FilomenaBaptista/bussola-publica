import json
from pathlib import Path

ficheiro = Path("data/raw/deputados_individuais/204379.json")

with open(ficheiro, "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

print("TIPO DO CONTEÚDO:")
print(type(dados))

print("\nCHAVES PRINCIPAIS:")
if isinstance(dados, dict):
    print(list(dados.keys()))

print("\nESTRUTURA DO JSON:")
print(json.dumps(dados, indent=4, ensure_ascii=False)[:5000])