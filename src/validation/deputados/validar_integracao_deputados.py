import pandas as pd

df_lista = pd.read_csv("data/processed/deputados.csv")
df_individuais = pd.read_csv(
    "data/processed/deputados_transformados.csv"
)

ids_lista = set(df_lista["id"])
ids_individuais = set(df_individuais["id"])

print("IDs na listagem:", len(ids_lista))
print("IDs individuais:", len(ids_individuais))

print("IDs comuns:", len(ids_lista & ids_individuais))
print("Só na listagem:", len(ids_lista - ids_individuais))
print("Só nos individuais:", len(ids_individuais - ids_lista))