import json
from pathlib import Path

# Caminho da pasta Raw
pasta_raw = Path("data/raw/deputados")

# Lista para armazenar todos os deputados
todos_deputados = []

# Buscar os ficheiros JSON
ficheiros = sorted(pasta_raw.glob("deputados_pagina_*.json"))

# Percorrer cada ficheiro
for ficheiro in ficheiros:

    with ficheiro.open("r", encoding="utf-8") as f:
        dados = json.load(f)

    # Extrair os deputados da chave "dados"
    deputados = dados["dados"]

    # Adicionar os deputados à lista geral
    todos_deputados.extend(deputados)

    print(f"{ficheiro.name}: {len(deputados)} registos adicionados")

# Criar estrutura consolidada
dados_consolidados = {
    "dados": todos_deputados,
    "total_registos": len(todos_deputados)
}

# Criar pasta de destino, caso não exista
pasta_destino = Path("data/raw/consolidado")
pasta_destino.mkdir(parents=True, exist_ok=True)

# Caminho do ficheiro final
ficheiro_saida = pasta_destino / "deputados.json"

# Guardar JSON consolidado
with ficheiro_saida.open("w", encoding="utf-8") as f:
    json.dump(
        dados_consolidados,
        f,
        ensure_ascii=False,
        indent=4
    )

print("\n" + "=" * 40)
print("CONSOLIDAÇÃO CONCLUÍDA")
print("=" * 40)

print("Total de deputados:", len(todos_deputados))
print("Ficheiro criado:", ficheiro_saida)