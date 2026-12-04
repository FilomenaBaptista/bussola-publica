import pandas as pd
from pathlib import Path

# Caminho do dataset transformado
ficheiro = Path("data/processed/deputados_transformados.csv")

# Ler dataset
df = pd.read_csv(ficheiro)

print("VALIDAÇÃO DO DATASET TRANSFORMADO")
print("=" * 50)

# 1. Dimensão
print("\n1. DIMENSÃO")
print("Linhas:", df.shape[0])
print("Colunas:", df.shape[1])

# 2. IDs duplicados
print("\n2. IDs DUPLICADOS")
print("IDs duplicados:", df["id"].duplicated().sum())

# 3. Linhas duplicadas
print("\n3. LINHAS DUPLICADAS")
print("Linhas duplicadas:", df.duplicated().sum())

# 4. Valores nulos
print("\n4. VALORES NULOS")
print(df.isnull().sum())

# 5. Tipos de dados
print("\n5. TIPOS DE DADOS")
print(df.dtypes)

# 6. Validar dimensão esperada
print("\n6. VALIDAÇÃO FINAL")

if df.shape == (513, 12):
    print("Dimensão correcta: PASSOU")
else:
    print("Dimensão incorrecta: FALHOU")

# 7. Validar IDs únicos
if df["id"].is_unique:
    print("IDs únicos: PASSOU")
else:
    print("IDs únicos: FALHOU")

# 8. Validar ausência de linhas duplicadas
if df.duplicated().sum() == 0:
    print("Sem linhas duplicadas: PASSOU")
else:
    print("Existem linhas duplicadas: FALHOU")