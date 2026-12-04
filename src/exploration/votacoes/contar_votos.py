import ijson

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

total_votos = 0

with open(CAMINHO_JSON, "rb") as ficheiro:
    for voto in ijson.items(ficheiro, "dados.item"):
        total_votos += 1

print(f"Total de registos de votos: {total_votos}")