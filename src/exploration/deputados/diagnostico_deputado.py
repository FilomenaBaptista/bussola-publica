import json
from pathlib import Path

pasta = Path("data/raw/deputados_individuais")
ficheiro = pasta / "204566.json"

with ficheiro.open("r", encoding="utf-8") as f:
    json_deputado = json.load(f)

dados = json_deputado["dados"]
status = dados.get("ultimoStatus", {})

print("DEPUTADO: 204566")
print("Nome:", dados.get("nomeCivil"))

print("\nCAMPOS DE DADOS PRINCIPAIS:")
print(list(dados.keys()))

print("\nCAMPOS DE ULTIMO STATUS:")
print(list(status.keys()))

print("\nPARTIDO:", status.get("siglaPartido"))
print("EMAIL:", status.get("email"))

print("DATA DO STATUS:", status.get("data"))
print("LEGISLATURA:", status.get("idLegislatura"))