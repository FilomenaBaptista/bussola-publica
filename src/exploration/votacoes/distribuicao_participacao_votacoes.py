import ijson
import pandas as pd
from collections import defaultdict

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

# Contar participantes por votação
votacoes = defaultdict(int)

with open(CAMINHO_JSON, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        id_votacao = registo["idVotacao"]
        votacoes[id_votacao] += 1

# Transformar em DataFrame
df = pd.DataFrame(
    list(votacoes.items()),
    columns=["id_votacao", "total_votos"]
)

# Estatísticas descritivas
print("\nESTATÍSTICAS DA PARTICIPAÇÃO")
print("--------------------------------")
print(f"Total de votações: {len(df)}")
print(f"Média: {df['total_votos'].mean():.2f}")
print(f"Mediana: {df['total_votos'].median():.2f}")
print(f"Mínimo: {df['total_votos'].min()}")
print(f"Máximo: {df['total_votos'].max()}")
print(f"Desvio padrão: {df['total_votos'].std():.2f}")

# Distribuição por faixas
faixas = [0, 50, 100, 200, 300, 400, 500]
labels = [
    "0–50",
    "51–100",
    "101–200",
    "201–300",
    "301–400",
    "401–500"
]

df["faixa_participacao"] = pd.cut(
    df["total_votos"],
    bins=faixas,
    labels=labels,
    include_lowest=True
)

distribuicao = df["faixa_participacao"].value_counts().sort_index()

print("\nDISTRIBUIÇÃO POR FAIXA DE PARTICIPAÇÃO")
print("--------------------------------")

for faixa, quantidade in distribuicao.items():
    percentual = (quantidade / len(df)) * 100

    print(
        f"{faixa}: {quantidade} votações "
        f"({percentual:.2f}%)"
    )