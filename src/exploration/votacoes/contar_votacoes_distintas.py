import ijson

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

votacoes = set()

with open(CAMINHO_JSON, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        votacoes.add(registo["idVotacao"])

print(f"Total de votações distintas: {len(votacoes)}")