import csv
from pathlib import Path

# Caminho do dataset
ficheiro = Path("data/processed/deputados_analitico.csv")

# Ler o CSV
with ficheiro.open("r", encoding="utf-8") as f:
    deputados = list(csv.DictReader(f))

# Métricas
total_registos = len(deputados)

ids = [
    deputado["id"]
    for deputado in deputados
]

ids_unicos = set(ids)

ufs = set(
    deputado["uf"]
    for deputado in deputados
)

partidos = set(
    deputado["partido"]
    for deputado in deputados
)

# Verificar campos obrigatórios
campos_obrigatorios = [
    "id",
    "nome",
    "partido",
    "uf",
    "legislatura"
]

registos_incompletos = []

for deputado in deputados:

    for campo in campos_obrigatorios:

        if not deputado[campo].strip():

            registos_incompletos.append({
                "id": deputado["id"],
                "campo": campo
            })

# Resultados
print("VALIDAÇÃO DO DATASET ANALÍTICO")
print("=" * 50)

print("Total de registos:", total_registos)
print("IDs:", len(ids))
print("IDs únicos:", len(ids_unicos))
print("Total de UFs:", len(ufs))
print("Total de partidos:", len(partidos))
print("Registos incompletos:", len(registos_incompletos))

print("\nVALIDAÇÕES")
print("-" * 50)

print("513 registos:", total_registos == 513)
print("IDs únicos:", len(ids) == len(ids_unicos))
print("27 UFs:", len(ufs) == 27)
print("21 partidos:", len(partidos) == 21)
print("Sem campos obrigatórios vazios:",
      len(registos_incompletos) == 0)

# Mostrar detalhes se houver problemas
if registos_incompletos:

    print("\nREGISTOS INCOMPLETOS")

    for problema in registos_incompletos:
        print(problema)