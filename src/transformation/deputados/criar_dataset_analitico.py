import json
import csv
from pathlib import Path

# Caminhos
ficheiro_raw = Path("data/raw/consolidado/deputados.json")
pasta_processed = Path("data/processed")

pasta_processed.mkdir(parents=True, exist_ok=True)

ficheiro_csv = pasta_processed / "deputados_analitico.csv"

# Ler os dados Raw
with ficheiro_raw.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Criar dataset analítico
with ficheiro_csv.open("w", newline="", encoding="utf-8") as f:

    campos = [
        "id",
        "nome",
        "partido",
        "uf",
        "legislatura",
        "email",
        "url_foto"
    ]

    writer = csv.DictWriter(f, fieldnames=campos)

    writer.writeheader()

    for deputado in deputados:

        writer.writerow({
            "id": deputado["uri"].split("/")[-1],
            "nome": deputado["nome"],
            "partido": deputado["siglaPartido"],
            "uf": deputado["siglaUf"],
            "legislatura": deputado["idLegislatura"],
            "email": deputado["email"],
            "url_foto": deputado["urlFoto"]
        })

print("Dataset analítico criado com sucesso!")
print("Ficheiro:", ficheiro_csv)
print("Total de registos:", len(deputados))