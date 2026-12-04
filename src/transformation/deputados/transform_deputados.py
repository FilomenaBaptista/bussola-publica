import json
import pandas as pd

from pathlib import Path

PASTA_RAW = Path("data/raw/deputados")

arquivos = list(PASTA_RAW.glob("*.json"))

print("Ficheiros encontrados:", len(arquivos))

registos = []

for arquivo in arquivos:

    with open(arquivo, "r", encoding="utf-8") as ficheiro:

        conteudo = json.load(ficheiro)

        registos.extend(conteudo["dados"])

print("Total de registos:", len(registos))

df = pd.json_normalize(registos)


print(df.head())

# Dimensões do DataFrame
print("\nDimensões:")
print(df.shape)

# Nome das colunas
print("\nColunas disponíveis:")
print(df.columns.tolist())

# Informações sobre os dados
print("\nInformações do DataFrame:")
df.info()

# Primeiros 10 registos
print("\nPrimeiros 10 deputados:")
print(df.head(10))

# 1. Verificar valores nulos
print("\nVALORES NULOS:")
print(df.isna().sum())


# 2. Verificar registos totalmente duplicados
print("\nREGISTOS DUPLICADOS:")
print(df.duplicated().sum())


# 3. Verificar IDs duplicados
print("\nIDENTIFICADORES DUPLICADOS:")
print(df.duplicated(subset=["id"]).sum())


# 4. Contar identificadores únicos
print("\nIDENTIFICADORES ÚNICOS:")
print(df["id"].nunique())

# Verificar valores vazios nas colunas de texto

colunas_texto = df.select_dtypes(include=["object", "string"]).columns

valores_vazios = df[colunas_texto].apply(
    lambda coluna: coluna.astype("string").str.strip().eq("").fillna(False).sum()
)

print("\nVALORES VAZIOS:")
print(valores_vazios)# Seleção das colunas necessárias

colunas_selecionadas = [
    "id",
    "nome",
    "siglaPartido",
    "siglaUf",
    "idLegislatura",
    "email",
    "urlFoto"
]

df_deputados = df[colunas_selecionadas].copy()

print("\nDATAFRAME SELECIONADO:")
print(df_deputados.head())

print("\nDIMENSÕES:")
print(df_deputados.shape)

print("\nCOLUNAS:")
print(df_deputados.columns.tolist())

# Padronizar nomes das colunas

df_deputados = df_deputados.rename(columns={
    "siglaPartido": "sigla_partido",
    "siglaUf": "sigla_uf",
    "idLegislatura": "id_legislatura",
    "urlFoto": "url_foto"
})

print("\nCOLUNAS PADRONIZADAS:")
print(df_deputados.columns.tolist())

# Verificar tipos de dados

print("\nTIPOS DE DADOS:")
print(df_deputados.dtypes)

print("\nINFORMAÇÕES DO DATAFRAME TRATADO:")
df_deputados.info()

# Verificar espaços no início e no fim dos valores

colunas_texto = [
    "nome",
    "sigla_partido",
    "sigla_uf",
    "email"
]

for coluna in colunas_texto:

    valores_com_espacos = df_deputados[
        df_deputados[coluna] != df_deputados[coluna].str.strip()
    ]

    print(f"\nColuna: {coluna}")
    print(f"Valores com espaços desnecessários: {len(valores_com_espacos)}")


# Padronização dos campos de texto

colunas_texto = [
    "nome",
    "sigla_partido",
    "sigla_uf",
    "email",
    "url_foto"
]

for coluna in colunas_texto:
    df_deputados[coluna] = df_deputados[coluna].str.strip()


# Guardar dados processados

# Guardar dados processados

PASTA_PROCESSED = Path("data/processed")

PASTA_PROCESSED.mkdir(parents=True, exist_ok=True)

ficheiro_csv = PASTA_PROCESSED / "deputados.csv"

df_deputados.to_csv(
    ficheiro_csv,
    index=False,
    encoding="utf-8"
)

print("\nDataset processado guardado com sucesso!")
print(f"Ficheiro: {ficheiro_csv}")


# Ler o CSV processado

df_validacao = pd.read_csv("data/processed/deputados.csv")

print("\nVALIDAÇÃO DO CSV")

print("Total de registos:", len(df_validacao))

print("Dimensões:", df_validacao.shape)

print("\nPrimeiros 5 registos:")
print(df_validacao.head())

print("\nIDs únicos:")
print(df_validacao["id"].nunique())