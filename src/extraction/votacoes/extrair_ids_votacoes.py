
import csv
import ijson
from pathlib import Path

# Configuração
FICHEIRO_ORIGEM = Path(
    "data/raw/votacoes/votacoesVotos_2025.json"
)

FICHEIRO_DESTINO = Path(
    "data/processed/ids_votacoes_2025.csv"
)

# Extrair IDs distintos
votacoes = set()

with open(FICHEIRO_ORIGEM, "rb") as ficheiro:
    registos = ijson.items(ficheiro, "dados.item")

    for registo in registos:
        id_votacao = registo.get("idVotacao")

        if id_votacao:
            votacoes.add(id_votacao)

# Exportar
FICHEIRO_DESTINO.parent.mkdir(
    parents=True,
    exist_ok=True
)

with open(
    FICHEIRO_DESTINO,
    "w",
    encoding="utf-8-sig",
    newline=""
) as ficheiro:

    escritor = csv.writer(ficheiro)
    escritor.writerow(["id_votacao"])

    for id_votacao in sorted(votacoes):
        escritor.writerow([id_votacao])

print("EXTRACÇÃO CONCLUÍDA")
print("Votações distintas:", len(votacoes))
print("Ficheiro:", FICHEIRO_DESTINO)
