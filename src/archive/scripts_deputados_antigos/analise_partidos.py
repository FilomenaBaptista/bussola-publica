import json
from pathlib import Path
from collections import Counter

# Caminho do dataset
ficheiro = Path("data/raw/consolidado/deputados.json")

# Ler os dados
with ficheiro.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Contar deputados por partido
partidos = Counter(
    deputado["siglaPartido"]
    for deputado in deputados
)

# Mostrar resultados
print("DEPUTADOS POR PARTIDO")
print("=" * 40)

for partido, quantidade in partidos.most_common():
    print(f"{partido}: {quantidade}")

print("\nTotal de partidos:", len(partidos))
print("Total de deputados:", sum(partidos.values()))