import ijson
import pandas as pd

CAMINHO_VOTACOES = "data/raw/votacoes/votacoesVotos_2025.json"
CAMINHO_DEPUTADOS = "data/processed/deputados_transformados.csv"

# Carregar dataset de deputados
df_deputados = pd.read_csv(CAMINHO_DEPUTADOS)

ids_deputados = set(df_deputados["id"].astype(str))

# Identificar IDs que aparecem nas votações
ids_votacoes = set()

with open(CAMINHO_VOTACOES, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        ids_votacoes.add(str(registo["deputado_"]["id"]))

# IDs sem correspondência
ids_apenas_votacoes = ids_votacoes - ids_deputados
ids_apenas_deputados = ids_deputados - ids_votacoes

# Investigar os deputados que aparecem apenas nas votações
deputados_sem_correspondencia = {}

with open(CAMINHO_VOTACOES, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):

        deputado = registo["deputado_"]
        id_deputado = str(deputado["id"])

        if id_deputado in ids_apenas_votacoes:

            deputados_sem_correspondencia[id_deputado] = {
                "id": id_deputado,
                "nome": deputado.get("nome"),
                "partido": deputado.get("siglaPartido"),
                "uf": deputado.get("siglaUf"),
                "legislatura": deputado.get("idLegislatura")
            }

# Mostrar deputados apenas nas votações
df_sem_correspondencia = pd.DataFrame(
    deputados_sem_correspondencia.values()
)

df_sem_correspondencia = df_sem_correspondencia.sort_values(
    by="nome"
)

print("\nDEPUTADOS APENAS NAS VOTAÇÕES")
print("------------------------------")
print(df_sem_correspondencia.to_string(index=False))

# Mostrar deputados apenas no dataset de deputados
df_apenas_deputados = df_deputados[
    df_deputados["id"].astype(str).isin(ids_apenas_deputados)
]

print("\nDEPUTADOS APENAS NO DATASET DE DEPUTADOS")
print("-----------------------------------------")
print(
    df_apenas_deputados[
        ["id", "nome", "partido", "uf", "legislatura"]
    ].to_string(index=False)
)