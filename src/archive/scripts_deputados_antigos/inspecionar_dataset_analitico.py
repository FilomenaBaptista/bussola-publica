import pandas as pd

# Caminho do dataset
ficheiro = "data/processed/deputados_analitico.csv"

# Ler o dataset
df = pd.read_csv(ficheiro)

# ==================================================
# INSPEÇÃO
# ==================================================

print("INSPEÇÃO DO DATASET ANALÍTICO")
print("=" * 50)

# Dimensão
print("\nDIMENSÃO")
print("Linhas:", df.shape[0])
print("Colunas:", df.shape[1])

# Colunas
print("\nCOLUNAS EXISTENTES")

for coluna in df.columns:

    print(coluna)

# Tipos de dados
print("\nTIPOS DE DADOS")

print(df.dtypes)

# Verificar ID
print("\nVALIDAÇÃO DO ID")

print("ID existe:", "id" in df.columns)

if "id" in df.columns:

    print("IDs únicos:", df["id"].nunique())

    print("IDs duplicados:", df["id"].duplicated().sum())

    print("IDs nulos:", df["id"].isna().sum())

# Valores nulos
print("\nVALORES NULOS POR COLUNA")

print(df.isnull().sum())

# Primeiras linhas
print("\nPRIMEIRAS 5 LINHAS")

print(df.head())