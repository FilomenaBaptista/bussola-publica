import json
import csv
from pathlib import Path
from collections import Counter

# Caminhos
ficheiro_raw = Path("data/raw/consolidado/deputados.json")
pasta_processed = Path("data/processed")

# Criar pasta caso não exista
pasta_processed.mkdir(parents=True, exist_ok=True)

ficheiro_csv = pasta_processed / "deputados_por_estado.csv"

# Ler dados Raw
with ficheiro_raw.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Contar deputados por Estado
estados = Counter(
    deputado["siglaUf"]
    for deputado in deputados
)

total_deputados = len(deputados)

# Criar dataset Processed
with ficheiro_csv.open("w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    # Cabeçalho
    writer.writerow([
        "uf",
        "quantidade_deputados",
        "percentagem_representatividade"
    ])

    # Dados
    for estado, quantidade in estados.most_common():

        percentagem = (quantidade / total_deputados) * 100

        writer.writerow([
            estado,
            quantidade,
            round(percentagem, 2)
        ])

print("Dataset Processed criado com sucesso!")
print("Ficheiro:", ficheiro_csv)
print("Total de UFs:", len(estados))
print("Total de deputados:", total_deputados)