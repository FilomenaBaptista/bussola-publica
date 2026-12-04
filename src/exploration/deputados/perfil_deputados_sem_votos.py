import ijson
import pandas as pd
from collections import Counter

CAMINHO_VOTACOES = "data/raw/votacoes/votacoesVotos_2025.json"
CAMINHO_DEPUTADOS = "data/processed/deputados_transformados.csv"

# Carregar dataset de deputados
df_deputados = pd.read_csv(CAMINHO_DEPUTADOS)

ids_deputados = set(df_deputados["id"].astype(str))

# Identificar IDs presentes nas votações
ids_votacoes = set()

with open(CAMINHO_VOTACOES, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        ids_votacoes.add(str(registo["deputado_"]["id"]))

# Deputados que não aparecem nas votações
ids_sem_votos = ids_deputados - ids_votacoes

# Filtrar os deputados
df_sem_votos = df_deputados[
    df_deputados["id"].astype(str).isin(ids_sem_votos)
].copy()

# Contar registos de votos para cada deputado
contagem_votos = Counter()

with open(CAMINHO_VOTACOES, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        id_deputado = str(registo["deputado_"]["id"])

        if id_deputado in ids_sem_votos:
            contagem_votos[id_deputado] += 1

# Adicionar contagem ao DataFrame
df_sem_votos["total_votos"] = (
    df_sem_votos["id"]
    .astype(str)
    .map(contagem_votos)
    .fillna(0)
    .astype(int)
)

# Ordenar
df_sem_votos = df_sem_votos.sort_values("nome")

print("\nDEPUTADOS SEM REGISTOS DE VOTOS")
print("--------------------------------")

print(
    df_sem_votos[
        ["id", "nome", "partido", "uf", "legislatura", "total_votos"]
    ].to_string(index=False)
)

print("\nRESUMO")
print("--------------------------------")
print(f"Total de deputados: {len(df_sem_votos)}")
print(f"Total de registos de votos: {df_sem_votos['total_votos'].sum()}")
print(f"Deputados com zero votos: {(df_sem_votos['total_votos'] == 0).sum()}")