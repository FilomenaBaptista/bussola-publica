import pandas as pd

# Ler os dois datasets
df_lista = pd.read_csv("data/processed/deputados.csv")

df_individuais = pd.read_csv(
    "data/processed/deputados_transformados.csv"
)

# Seleccionar apenas o ID e o email da listagem
df_emails = df_lista[["id", "email"]]

# Integrar os datasets através do ID
df_integrado = df_individuais.merge(
    df_emails,
    on="id",
    how="left",
    suffixes=("", "_lista")
)

# Recuperar emails da listagem
df_integrado["email"] = df_integrado["email_lista"]

# Remover a coluna auxiliar
df_integrado = df_integrado.drop(columns=["email_lista"])

# Validar
print("TOTAL DE REGISTOS:", len(df_integrado))
print("IDs únicos:", df_integrado["id"].nunique())
print("Emails preenchidos:", df_integrado["email"].notna().sum())
print("Emails vazios:", df_integrado["email"].isna().sum())

# Verificar Marreca Filho
print("\nMARRECA FILHO:")
print(
    df_integrado[df_integrado["id"] == 204566][
        ["id", "nome", "partido", "email"]
    ].to_string(index=False)
)

# Guardar num novo ficheiro
df_integrado.to_csv(
    "data/processed/deputados_integrados_teste.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nDataset integrado guardado com sucesso!")

print("\nVALIDAÇÃO DE QUALIDADE")

print("\nColunas:")
print(df_integrado.columns.tolist())

print("\nValores nulos por coluna:")
print(df_integrado.isna().sum())

print("\nRegistos duplicados:")
print(df_integrado.duplicated(subset=["id"]).sum())

print("\nDimensões:")
print(df_integrado.shape)

print("\nDEPUTADOS COM UF DE NASCIMENTO EM FALTA:")

print(
    df_integrado[
        df_integrado["uf_nascimento"].isna()
    ][["id", "nome", "municipio_nascimento", "uf_nascimento"]]
)

print("\nDEPUTADOS COM ESCOLARIDADE EM FALTA:")

print(
    df_integrado[
        df_integrado["escolaridade"].isna()
    ][["id", "nome", "escolaridade"]]
)

print("\nVERIFICAÇÃO DOS JSON INDIVIDUAIS")

from pathlib import Path
import json

pasta = Path("data/raw/deputados_individuais")

ids = [81055, 175765, 220590, 220700, 227991, 233594]

for id_deputado in ids:

    ficheiro = pasta / f"{id_deputado}.json"

    with ficheiro.open("r", encoding="utf-8") as f:
        dados = json.load(f)["dados"]

    print(
        id_deputado,
        dados.get("nomeCivil"),
        "| UF:", dados.get("ufNascimento"),
        "| Escolaridade:", dados.get("escolaridade")
    )