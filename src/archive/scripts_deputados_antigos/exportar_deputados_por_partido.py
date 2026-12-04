import json
import csv
from pathlib import Path
from collections import Counter

# Caminhos
ficheiro_raw = Path("data/raw/consolidado/deputados.json")
pasta_processed = Path("data/processed")

pasta_processed.mkdir(parents=True, exist_ok=True)

ficheiro_csv = pasta_processed / "deputados_por_partido.csv"

# Ler os dados Raw
with ficheiro_raw.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Contar deputados por partido
partidos = Counter(
    deputado["siglaPartido"]
    for deputado in deputados
)

total_deputados = len(deputados)

# Exportar para CSV
with ficheiro_csv.open("w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow([
        "partido",
        "quantidade_deputados",
        "percentagem_representatividade"
    ])

    for partido, quantidade in partidos.most_common():

        percentagem = (quantidade / total_deputados) * 100

        writer.writerow([
            partido,
            quantidade,
            round(percentagem, 2)
        ])

print("Dataset Processed criado com sucesso!")
print("Ficheiro:", ficheiro_csv)
print("Total de partidos:", len(partidos))
print("Total de deputados:", total_deputados)