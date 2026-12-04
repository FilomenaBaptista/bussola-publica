import json
from pathlib import Path

# Caminho do dataset consolidado
ficheiro = Path("data/raw/consolidado/deputados.json")

# Ler o JSON
with ficheiro.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Escolher um deputado para analisar
deputado = deputados[0]

print("ESTRUTURA DE UM REGISTO")
print("=" * 50)

print("Nome:", deputado["nome"])
print("\nCampos disponíveis:")

for campo, valor in deputado.items():
    print(f"{campo}: {valor}")