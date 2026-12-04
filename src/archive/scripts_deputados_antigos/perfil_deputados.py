import json
from pathlib import Path
from collections import Counter

# Caminho do dataset consolidado
ficheiro = Path("data/raw/consolidado/deputados.json")

# Ler os dados
with ficheiro.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Descobrir todos os campos existentes
todos_campos = set()

for deputado in deputados:
    todos_campos.update(deputado.keys())

print("DATA PROFILING — DEPUTADOS")
print("=" * 50)

print("Total de registos:", len(deputados))
print("Total de campos:", len(todos_campos))

print("\nANÁLISE DOS CAMPOS")
print("-" * 50)

for campo in sorted(todos_campos):

    valores = [deputado.get(campo) for deputado in deputados]

    nulos = sum(valor is None for valor in valores)

    vazios = sum(
        valor == ""
        for valor in valores
        if isinstance(valor, str)
    )

    ausentes = sum(campo not in deputado for deputado in deputados)

    tipos = Counter(
        type(valor).__name__
        for valor in valores
    )

    print(f"\nCampo: {campo}")
    print("Tipos:", dict(tipos))
    print("Nulos:", nulos)
    print("Strings vazias:", vazios)
    print("Campo ausente:", ausentes)