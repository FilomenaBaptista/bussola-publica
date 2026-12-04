
import pandas as pd
from pathlib import Path

# ==================================================
# CAMINHOS
# ==================================================

PASTA = Path("data/processed")

ARQUIVO_VOTOS = PASTA / "votos_deputados_2025.csv"
ARQUIVO_VOTACOES = PASTA / "votacoes_transformadas.csv"

# ==================================================
# LEITURA
# ==================================================

votos = pd.read_csv(
    ARQUIVO_VOTOS,
    dtype={
        "id_votacao": str,
        "id_deputado": str
    }
)

votacoes = pd.read_csv(
    ARQUIVO_VOTACOES,
    dtype={"id_votacao": str}
)

# ==================================================
# VALIDAR IDENTIFICADORES
# ==================================================

ids_votacoes = set(votacoes["id_votacao"].dropna())

ids_votacoes_votos = set(votos["id_votacao"].dropna())

# Votos sem votação correspondente
votacoes_inexistentes = (
    ~votos["id_votacao"].isin(ids_votacoes)
).sum()

# IDs vazios
ids_votacao_nulos = votos["id_votacao"].isna().sum()
ids_deputado_nulos = votos["id_deputado"].isna().sum()

# ==================================================
# DUPLICAÇÃO
# ==================================================

duplicados = votos.duplicated(
    subset=["id_votacao", "id_deputado"]
).sum()

# ==================================================
# RESULTADOS
# ==================================================

print("\nVALIDAÇÃO CRUZADA DOS VOTOS")
print("=" * 50)

print("\nQUANTIDADES")
print("Total de votos:", len(votos))
print("Votações identificadas:", len(ids_votacoes_votos))
print("Deputados identificados:", votos["id_deputado"].nunique())

print("\nIDENTIFICADORES")
print("IDs de votação nulos:", ids_votacao_nulos)
print("IDs de deputado nulos:", ids_deputado_nulos)

print("\nINTEGRIDADE REFERENCIAL")
print("Votos sem votação correspondente:", votacoes_inexistentes)

print("\nDUPLICAÇÃO")
print("Possíveis votos duplicados:", duplicados)

# ==================================================
# APROVAÇÃO
# ==================================================

if all([
    ids_votacao_nulos == 0,
    ids_deputado_nulos == 0,
    votacoes_inexistentes == 0,
    duplicados == 0
]):
    print("\nVALIDAÇÃO APROVADA")
else:
    print("\nVALIDAÇÃO REPROVADA — INVESTIGAR RESULTADOS")
