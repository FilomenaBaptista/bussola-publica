
import pandas as pd
from pathlib import Path

# ==================================================
# CONFIGURAÇÕES
# ==================================================

ARQUIVO = Path("data/processed/historico_deputados.csv")

PASTA_RAW = Path("data/raw/deputados/historicos_votacoes")

# ==================================================
# LEITURA
# ==================================================

df = pd.read_csv(ARQUIVO)

# ==================================================
# VALIDAÇÕES
# ==================================================

# 1. Quantidades
total_registos = len(df)
total_deputados = df["id_deputado"].nunique()

# 2. Valores nulos
ids_nulos = df["id_deputado"].isna().sum()
legislaturas_nulas = df["id_legislatura"].isna().sum()
datas_nulas = df["data_hora"].isna().sum()

# 3. Datas inválidas
datas_convertidas = pd.to_datetime(
    df["data_hora"],
    errors="coerce"
)

datas_invalidas = datas_convertidas.isna().sum()

# 4. Registos exactamente duplicados
duplicados = df.duplicated().sum()

# 5. Comparação dos deputados RAW vs PROCESSED
ficheiros_raw = list(
    PASTA_RAW.glob("*_historico.json")
)

ids_raw = {
    int(ficheiro.stem.replace("_historico", ""))
    for ficheiro in ficheiros_raw
}

ids_processados = set(
    df["id_deputado"].dropna().astype(int)
)

deputados_em_falta = ids_raw - ids_processados
deputados_adicionais = ids_processados - ids_raw

# ==================================================
# RESULTADOS
# ==================================================

print("\nVALIDAÇÃO DOS HISTÓRICOS DOS DEPUTADOS")
print("=" * 55)

print("\nQUANTIDADES")
print("Total de eventos:", total_registos)
print("Deputados distintos:", total_deputados)
print("Ficheiros RAW:", len(ficheiros_raw))

print("\nVALORES NULOS")
print("IDs de deputados:", ids_nulos)
print("IDs de legislatura:", legislaturas_nulas)
print("Datas:", datas_nulas)

print("\nQUALIDADE DOS DADOS")
print("Datas inválidas:", datas_invalidas)
print("Registos exactamente duplicados:", duplicados)

print("\nCOMPARAÇÃO RAW VS PROCESSED")
print("Deputados em falta:", len(deputados_em_falta))
print("Deputados adicionais:", len(deputados_adicionais))

if deputados_em_falta:
    print("IDs em falta:", sorted(deputados_em_falta))

if deputados_adicionais:
    print("IDs adicionais:", sorted(deputados_adicionais))

# ==================================================
# APROVAÇÃO
# ==================================================

validacao_aprovada = all([
    ids_nulos == 0,
    datas_invalidas == 0,
    duplicados == 0,
    len(deputados_em_falta) == 0,
    len(deputados_adicionais) == 0,
    total_deputados == 52
])

print("\nRESULTADO FINAL")

if validacao_aprovada:
    print("VALIDAÇÃO APROVADA")
else:
    print("VALIDAÇÃO REPROVADA — INVESTIGAR RESULTADOS")
