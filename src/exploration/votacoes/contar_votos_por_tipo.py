import ijson
from collections import Counter

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

tipos_votos = Counter()

with open(CAMINHO_JSON, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        tipo_voto = registo["voto"]
        tipos_votos[tipo_voto] += 1

print("Votos por tipo:")
print("--------------------")

for tipo, quantidade in tipos_votos.items():
    print(f"{tipo}: {quantidade}")