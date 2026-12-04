import pandas as pd

print("========== TESTE NOVO ==========")

df = pd.read_csv("data/processed/deputados_final.csv")

print("Dataset carregado!")
print("Total de linhas:", len(df))

print("\nValores da coluna partido:")
print(df["partido"].value_counts(dropna=False))

print("\nTotal contabilizado:")
print(df["partido"].value_counts(dropna=False).sum())

print("\nPartidos distintos:")
print(df["partido"].nunique())

print("\nValores nulos:")
print(df["partido"].isnull().sum())

print("\n========== TESTE TERMINADO ==========")

print("\nDISTRIBUIÇÃO PERCENTUAL POR PARTIDO")
print("=" * 50)

distribuicao_partidos = df["partido"].value_counts(normalize=True) * 100

print(distribuicao_partidos.round(2))

print("\nDISTRIBUIÇÃO PERCENTUAL COMPLETA")
print("=" * 50)

distribuicao_partidos = (
    df["partido"]
    .value_counts(normalize=True)
    .mul(100)
)

print(distribuicao_partidos.to_string())

print("\nTotal das percentagens:")
print(distribuicao_partidos.sum().round(2), "%")

print("\nTotal de partidos:")
print(len(distribuicao_partidos))

print("\nTABELA COMPLETA DE DISTRIBUIÇÃO POR PARTIDO")
print("=" * 60)

tabela_partidos = df["partido"].value_counts().to_frame("deputados")

tabela_partidos["percentagem"] = (
    df["partido"].value_counts(normalize=True) * 100
).round(2)

print(tabela_partidos.to_string())

print("\nVALIDAÇÃO")
print("Total de deputados:", tabela_partidos["deputados"].sum())
print("Total de partidos:", len(tabela_partidos))
print("Total de percentagens:", tabela_partidos["percentagem"].sum())

# Guardar a tabela analítica
tabela_partidos.to_csv(
    "data/processed/distribuicao_partidos.csv",
    encoding="utf-8"
)

print("\nDISTRIBUIÇÃO DE DEPUTADOS POR UF")
print("=" * 50)

distribuicao_uf = df["uf"].value_counts()

print(distribuicao_uf.to_string())

print("\nVALIDAÇÃO DA DISTRIBUIÇÃO POR UF")
print("=" * 50)

print("Total de deputados:", distribuicao_uf.sum())
print("Quantidade de UFs:", len(distribuicao_uf))
print("Valores nulos:", df["uf"].isnull().sum())

print("\nDISTRIBUIÇÃO PERCENTUAL POR UF")
print("=" * 50)

distribuicao_uf_percentual = (
    df["uf"]
    .value_counts(normalize=True)
    .mul(100)
)

print(distribuicao_uf_percentual.round(2).to_string())

print("\nTotal das percentagens:")
print(distribuicao_uf_percentual.sum().round(2), "%")

print("\nTABELA DE DISTRIBUIÇÃO POR UF")
print("=" * 50)

tabela_uf = df["uf"].value_counts().to_frame("deputados")

tabela_uf["percentagem"] = (
    df["uf"].value_counts(normalize=True) * 100
).round(2)

print(tabela_uf.to_string())

print("\nVALIDAÇÃO")
print("Total de deputados:", tabela_uf["deputados"].sum())
print("Total de UFs:", len(tabela_uf))
print("Total das percentagens:", tabela_uf["percentagem"].sum())

# Guardar a tabela analítica
tabela_uf.to_csv(
    "data/processed/distribuicao_uf.csv",
    encoding="utf-8"
)

print("\nDISTRIBUIÇÃO POR ESCOLARIDADE")
print("=" * 50)

distribuicao_escolaridade = df["escolaridade"].value_counts(dropna=False)

print(distribuicao_escolaridade.to_string())

print("\nVALIDAÇÃO")
print("Total de registos:", distribuicao_escolaridade.sum())
print("Categorias de escolaridade:", df["escolaridade"].nunique())
print("Valores nulos:", df["escolaridade"].isnull().sum())

print("\nDISTRIBUIÇÃO POR ESCOLARIDADE (%)")
print("=" * 50)

distribuicao_escolaridade_percentual = (
    df["escolaridade"]
    .value_counts(dropna=False, normalize=True) * 100
)

print(distribuicao_escolaridade_percentual.round(2).to_string())

print("\nTABELA ANALÍTICA — ESCOLARIDADE")
print("=" * 60)

tabela_escolaridade = pd.DataFrame({
    "Quantidade": df["escolaridade"].value_counts(dropna=False),
    "Percentagem": df["escolaridade"].value_counts(
        dropna=False, normalize=True
    ) * 100
})

tabela_escolaridade["Percentagem"] = (
    tabela_escolaridade["Percentagem"].round(2)
)

tabela_escolaridade.index = tabela_escolaridade.index.fillna(
    "Não informado"
)

print(tabela_escolaridade.to_string())

print("\nDISTRIBUIÇÃO POR CONDIÇÃO ELEITORAL")
print("=" * 50)

distribuicao_condicao = df["condicao_eleitoral"].value_counts(
    dropna=False
)

print(distribuicao_condicao.to_string())

print("\nVALIDAÇÃO")
print("Total de registos:", distribuicao_condicao.sum())
print("Valores nulos:", df["condicao_eleitoral"].isnull().sum())

print("\nDISTRIBUIÇÃO POR CONDIÇÃO ELEITORAL (%)")
print("=" * 50)

percentual_condicao = (
    df["condicao_eleitoral"]
    .value_counts(dropna=False, normalize=True) * 100
)

print(percentual_condicao.round(2).to_string())

print("\nTABELA ANALÍTICA — CONDIÇÃO ELEITORAL")
print("=" * 60)

tabela_condicao = pd.DataFrame({
    "Quantidade": df["condicao_eleitoral"].value_counts(dropna=False),
    "Percentagem": df["condicao_eleitoral"].value_counts(
        dropna=False, normalize=True
    ) * 100
})

tabela_condicao["Percentagem"] = (
    tabela_condicao["Percentagem"].round(2)
)

print(tabela_condicao.to_string())

print("\nDISTRIBUIÇÃO POR SITUAÇÃO PARLAMENTAR")
print("=" * 50)

distribuicao_situacao = df["situacao_parlamentar"].value_counts(
    dropna=False
)

print(distribuicao_situacao.to_string())

print("\nVALIDAÇÃO")
print("Total de registos:", distribuicao_situacao.sum())
print("Valores nulos:", df["situacao_parlamentar"].isnull().sum())

print("\nDISTRIBUIÇÃO POR SITUAÇÃO PARLAMENTAR")
print("=" * 50)

distribuicao_situacao = df["situacao_parlamentar"].value_counts(
    dropna=False
)

print(distribuicao_situacao.to_string())

print("\nVALIDAÇÃO")
print("Total de registos:", distribuicao_situacao.sum())
print("Valores nulos:", df["situacao_parlamentar"].isnull().sum())

print("\nDISTRIBUIÇÃO POR SITUAÇÃO PARLAMENTAR (%)")
print("=" * 50)

percentual_situacao = (
    df["situacao_parlamentar"]
    .value_counts(dropna=False, normalize=True) * 100
)

print(percentual_situacao.round(2).to_string())