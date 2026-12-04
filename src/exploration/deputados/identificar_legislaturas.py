
import pandas as pd
from pathlib import Path

arquivos = [
    Path("data/processed/votos_deputados_2025.csv"),
    Path("data/processed/historico_deputados.csv")
]

legislaturas = set()

for arquivo in arquivos:

    df = pd.read_csv(arquivo)

    if "id_legislatura" in df.columns:
        ids = df["id_legislatura"].dropna().astype(int)
        legislaturas.update(ids.unique())

print("\nLEGISLATURAS IDENTIFICADAS")
print("=" * 40)

for identificador in sorted(legislaturas):
    print(identificador)

print("\nTotal de legislaturas:", len(legislaturas))
