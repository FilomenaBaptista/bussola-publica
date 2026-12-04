import json
from pathlib import Path

# Caminho do ficheiro consolidado
ficheiro = Path("data/raw/consolidado/deputados.json")

# Ler o JSON
with ficheiro.open("r", encoding="utf-8") as f:
    dados = json.load(f)

# Extrair os deputados
deputados = dados["dados"]

# Extrair os IDs
ids = [deputado["id"] for deputado in deputados]

# Validar
print("VALIDAÇÃO DO CONSOLIDADO")
print("=" * 40)

print("Total declarado:", dados["total_registos"])
print("Total real:", len(deputados))
print("IDs únicos:", len(set(ids)))
print("Duplicados:", len(ids) - len(set(ids)))
print("Ficheiro existe:", ficheiro.exists())

# Verificar consistência
if (
    dados["total_registos"] == len(deputados)
    and len(ids) == len(set(ids))
):
    print("\n✅ CONSOLIDADO VALIDADO COM SUCESSO!")
else:
    print("\n❌ Foram encontradas inconsistências!")