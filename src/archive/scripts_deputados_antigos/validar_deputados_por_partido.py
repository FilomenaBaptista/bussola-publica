import csv
from pathlib import Path

ficheiro = Path("data/processed/deputados_por_partido.csv")

# Ler o CSV
with ficheiro.open("r", encoding="utf-8") as f:
    dados = list(csv.DictReader(f))

# Calcular métricas
total_partidos = len(dados)

total_deputados = sum(
    int(registo["quantidade_deputados"])
    for registo in dados
)

total_percentagem = sum(
    float(registo["percentagem_representatividade"])
    for registo in dados
)

# Mostrar resultados
print("VALIDAÇÃO DO DATASET POR PARTIDO")
print("=" * 40)

print("Total de partidos:", total_partidos)
print("Total de deputados:", total_deputados)
print("Total de percentagens:", round(total_percentagem, 2))

print("\nVALIDAÇÕES")

print("21 partidos:", total_partidos == 21)
print("513 deputados:", total_deputados == 513)

print(
    "Percentagens próximas de 100%:",
    abs(total_percentagem - 100) <= 0.05
)