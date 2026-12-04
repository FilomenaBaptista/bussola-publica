import ijson
import pandas as pd
from collections import defaultdict

CAMINHO_VOTACOES = "data/raw/votacoes/votacoesVotos_2025.json"
CAMINHO_DEPUTADOS = "data/processed/deputados_transformados.csv"

# IDs do dataset de deputados
df_deputados = pd.read_csv(CAMINHO_DEPUTADOS)
ids_deputados = set(df_deputados["id"].astype(str))

# Identificar deputados nas votações
ids_votacoes = set()

with open(CAMINHO_VOTACOES, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        ids_votacoes.add(str(registo["deputado_"]["id"]))

# Deputados sem correspondência
ids_sem_correspondencia = ids_votacoes - ids_deputados

# Estrutura para acumular estatísticas
perfil = defaultdict(lambda: {
    "nome": None,
    "partido": None,
    "uf": None,
    "total_votos": 0,
    "primeira_data": None,
    "ultima_data": None
})

# Percorrer novamente o JSON e calcular estatísticas
with open(CAMINHO_VOTACOES, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):

        deputado = registo["deputado_"]
        id_deputado = str(deputado["id"])

        if id_deputado in ids_sem_correspondencia:

            data = registo.get("dataHoraVoto")

            dados = perfil[id_deputado]

            dados["nome"] = deputado.get("nome")
            dados["partido"] = deputado.get("siglaPartido")
            dados["uf"] = deputado.get("siglaUf")
            dados["total_votos"] += 1

            if data:
                if dados["primeira_data"] is None or data < dados["primeira_data"]:
                    dados["primeira_data"] = data

                if dados["ultima_data"] is None or data > dados["ultima_data"]:
                    dados["ultima_data"] = data

# Criar DataFrame
df_perfil = pd.DataFrame.from_dict(perfil, orient="index")

df_perfil.index.name = "id"
df_perfil = df_perfil.reset_index()

# Ordenar por total de votos
df_perfil = df_perfil.sort_values(
    by="total_votos",
    ascending=False
)

print("\nPERFIL DOS DEPUTADOS SEM CORRESPONDÊNCIA")
print("----------------------------------------")
print(df_perfil.to_string(index=False))

print("\nRESUMO")
print("----------------------------------------")
print(f"Total de deputados analisados: {len(df_perfil)}")
print(f"Total de registos de votos: {df_perfil['total_votos'].sum()}")