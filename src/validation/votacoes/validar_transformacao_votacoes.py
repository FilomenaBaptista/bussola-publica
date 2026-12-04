
import pandas as pd
from pathlib import Path

# ==================================================
# CONFIGURAÇÕES
# ==================================================

PASTA = Path("data/processed")

ARQUIVO_VOTACOES = PASTA / "votacoes_transformadas.csv"
ARQUIVO_PROPOSICOES = PASTA / "proposicoes_transformadas.csv"
ARQUIVO_RELACOES = PASTA / "votacao_proposicao.csv"

# ==================================================
# LEITURA
# ==================================================

votacoes = pd.read_csv(ARQUIVO_VOTACOES, dtype={"id_votacao": str})
proposicoes = pd.read_csv(ARQUIVO_PROPOSICOES)
relacoes = pd.read_csv(
    ARQUIVO_RELACOES,
    dtype={"id_votacao": str}
)

# Normalizar IDs para comparação
votacoes["id_votacao"] = votacoes["id_votacao"].astype(str)
relacoes["id_proposicao"] = relacoes["id_proposicao"].astype(str)
proposicoes["id_proposicao"] = proposicoes["id_proposicao"].astype(str)

# ==================================================
# VALIDAÇÕES
# ==================================================

# 1. Quantidades
total_votacoes = len(votacoes)
total_proposicoes = len(proposicoes)
total_relacoes = len(relacoes)

# 2. IDs duplicados
duplicados_votacoes = votacoes["id_votacao"].duplicated().sum()
duplicados_proposicoes = proposicoes["id_proposicao"].duplicated().sum()

duplicados_relacoes = relacoes.duplicated(
    subset=["id_votacao", "id_proposicao", "tipo_relacao"]
).sum()

# 3. IDs nulos
nulos_votacoes = votacoes["id_votacao"].isna().sum()
nulos_proposicoes = proposicoes["id_proposicao"].isna().sum()

# 4. Integridade referencial
ids_votacoes = set(votacoes["id_votacao"])
ids_proposicoes = set(proposicoes["id_proposicao"])

votacoes_inexistentes = (
    ~relacoes["id_votacao"].isin(ids_votacoes)
).sum()

proposicoes_inexistentes = (
    ~relacoes["id_proposicao"].isin(ids_proposicoes)
).sum()

# ==================================================
# RESULTADO
# ==================================================

print("\nVALIDAÇÃO DA TRANSFORMAÇÃO DAS VOTAÇÕES")
print("=" * 55)

print("\nQUANTIDADES")
print("Votações:", total_votacoes)
print("Proposições:", total_proposicoes)
print("Relações:", total_relacoes)

print("\nDUPLICADOS")
print("Votações:", duplicados_votacoes)
print("Proposições:", duplicados_proposicoes)
print("Relações:", duplicados_relacoes)

print("\nVALORES NULOS")
print("IDs de votação:", nulos_votacoes)
print("IDs de proposição:", nulos_proposicoes)

print("\nINTEGRIDADE REFERENCIAL")
print("Votações inexistentes:", votacoes_inexistentes)
print("Proposições inexistentes:", proposicoes_inexistentes)

# ==================================================
# APROVAÇÃO
# ==================================================

validacao_aprovada = all([
    total_votacoes == 550,
    duplicados_votacoes == 0,
    duplicados_proposicoes == 0,
    duplicados_relacoes == 0,
    nulos_votacoes == 0,
    nulos_proposicoes == 0,
    votacoes_inexistentes == 0,
    proposicoes_inexistentes == 0
])

if validacao_aprovada:
    print("\nVALIDAÇÃO APROVADA")
else:
    print("\nVALIDAÇÃO REPROVADA — VERIFICAR RESULTADOS")
