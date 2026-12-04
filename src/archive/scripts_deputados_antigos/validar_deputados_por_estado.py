import csv
from pathlib import Path

ficheiro = Path("data/processed/deputados_por_estado.csv")

# Ler CSV
with ficheiro.open("r", encoding="utf-8") as f:
    dados = list(csv.DictReader(f))

# Validações
total_ufs = len(dados)

total_deputados = sum(
    int(registo["quantidade_deputados"])
    for registo in dados
)

total_percentagem = sum(
    float(registo["percentagem_representatividade"])
    for registo in dados
)

print("VALIDAÇÃO DO DATASET PROCESSED")
print("=" * 40)

print("Total de UFs:", total_ufs)
print("Total de deputados:", total_deputados)
print("Total de percentagens:", round(total_percentagem, 2))

print("\nVALIDAÇÕES")

print("27 UFs:", total_ufs == 27)
print("513 deputados:", total_deputados == 513)
print("Percentagens próximas de 100%:",
      abs(total_percentagem - 100) <= 0.05)