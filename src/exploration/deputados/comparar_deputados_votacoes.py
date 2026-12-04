import ijson
import pandas as pd

CAMINHO_VOTACOES = "data/raw/votacoes/votacoesVotos_2025.json"
CAMINHO_DEPUTADOS = "data/processed/deputados_transformados.csv"

# IDs do dataset de deputados
df_deputados = pd.read_csv(CAMINHO_DEPUTADOS)

ids_deputados = set(
    df_deputados["id"].astype(str)
)

# IDs encontrados no dataset de votações
ids_votacoes = set()

with open(CAMINHO_VOTACOES, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        id_deputado = str(registo["deputado_"]["id"])
        ids_votacoes.add(id_deputado)

# Comparação
ids_comuns = ids_deputados.intersection(ids_votacoes)
ids_apenas_votacoes = ids_votacoes.difference(ids_deputados)
ids_apenas_deputados = ids_deputados.difference(ids_votacoes)

print("RESULTADO DA COMPARAÇÃO")
print("------------------------------")
print(f"Deputados no dataset de deputados: {len(ids_deputados)}")
print(f"Deputados nas votações: {len(ids_votacoes)}")
print(f"IDs em comum: {len(ids_comuns)}")
print(f"IDs apenas nas votações: {len(ids_apenas_votacoes)}")
print(f"IDs apenas nos deputados: {len(ids_apenas_deputados)}")

print("\nIDs apenas nas votações:")
print(sorted(ids_apenas_votacoes))

print("\nIDs apenas nos deputados:")
print(sorted(ids_apenas_deputados))