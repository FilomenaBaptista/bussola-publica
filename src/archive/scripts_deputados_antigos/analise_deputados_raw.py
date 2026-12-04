import json
from pathlib import Path

pasta = Path("data/raw/deputados")

ficheiros = list(pasta.glob("*.json"))

total_deputados = 0
ids = []

for ficheiro in ficheiros:
    with ficheiro.open("r", encoding="utf-8") as f:
        dados = json.load(f)

    deputados = dados["dados"]

    total_deputados += len(deputados)

    ids.extend(deputado["id"] for deputado in deputados)

    print(f"{ficheiro.name}: {len(deputados)} deputados")

print("\nRESUMO")
print("-" * 40)

print("Ficheiros:", len(ficheiros))
print("Total de registos:", total_deputados)
print("IDs únicos:", len(set(ids)))
print("IDs duplicados:", len(ids) - len(set(ids)))