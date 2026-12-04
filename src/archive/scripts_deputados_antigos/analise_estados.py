import json
from pathlib import Path
from collections import Counter

# Caminho do dataset
ficheiro = Path("data/raw/consolidado/deputados.json")

# Ler os dados
with ficheiro.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Contar deputados por Estado
estados = Counter(
    deputado["siglaUf"]
    for deputado in deputados
)

# Mostrar resultados
print("DEPUTADOS POR ESTADO")
print("=" * 50)

total_deputados = len(deputados)

for estado, quantidade in estados.most_common():

    percentagem = (quantidade / total_deputados) * 100

    print(
        f"{estado}: {quantidade} deputados "
        f"({percentagem:.2f}%)"
    )

print("\nTotal de Estados/UF:", len(estados))
print("Total de deputados:", total_deputados)