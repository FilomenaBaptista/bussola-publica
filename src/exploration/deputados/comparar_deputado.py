import json
import pandas as pd
from pathlib import Path

# Consultar a listagem geral
df = pd.read_csv("data/processed/deputados.csv")

deputado = df[df["id"] == 204566]

print("DADOS DA LISTAGEM GERAL:")
print(deputado.to_string(index=False))

# Consultar o JSON individual
ficheiro = Path("data/raw/deputados_individuais/204566.json")

with ficheiro.open("r", encoding="utf-8") as f:
    dados = json.load(f)["dados"]

status = dados["ultimoStatus"]

print("\nDADOS DO JSON INDIVIDUAL:")
print("Data:", status.get("data"))
print("Partido:", status.get("siglaPartido"))
print("Email:", status.get("email"))