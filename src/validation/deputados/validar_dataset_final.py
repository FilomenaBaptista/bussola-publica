import pandas as pd


# ==========================================
# 1. CARREGAR DATASET FINAL
# ==========================================

ficheiro = "data/processed/deputados_final.csv"

df = pd.read_csv(ficheiro)


# ==========================================
# 2. DEFINIR COLUNAS ESPERADAS
# ==========================================

colunas_esperadas = [
    "id",
    "nome",
    "partido",
    "uf",
    "legislatura",
    "email",
    "url_foto",
    "municipio_nascimento",
    "uf_nascimento",
    "escolaridade",
    "condicao_eleitoral",
    "situacao_parlamentar"
]


# ==========================================
# 3. DIMENSÃO
# ==========================================

print("VALIDAÇÃO DO DATASET FINAL")
print("=" * 50)

print("\nDIMENSÃO")

print("Total de registos:", len(df))

print("Total de colunas:", len(df.columns))


# ==========================================
# 4. VALIDAR COLUNAS
# ==========================================

colunas_em_falta = [
    coluna
    for coluna in colunas_esperadas
    if coluna not in df.columns
]

colunas_extra = [
    coluna
    for coluna in df.columns
    if coluna not in colunas_esperadas
]

print("\nVALIDAÇÃO DAS COLUNAS")

print("Colunas esperadas:", len(colunas_esperadas))

print("Colunas existentes:", len(df.columns))

print("Colunas em falta:", colunas_em_falta)

print("Colunas extra:", colunas_extra)


# ==========================================
# 5. VALIDAR IDs
# ==========================================

print("\nVALIDAÇÃO DOS IDs")

print("IDs únicos:", df["id"].nunique())

print("IDs duplicados:", df["id"].duplicated().sum())

print("IDs nulos:", df["id"].isnull().sum())


# ==========================================
# 6. VALORES NULOS
# ==========================================

print("\nVALORES NULOS POR COLUNA")

print(df.isnull().sum())


# ==========================================
# 7. VALIDAR DIMENSÃO ESPERADA
# ==========================================

validacao_registos = len(df) == 513

validacao_colunas = len(colunas_em_falta) == 0

validacao_ids_unicos = df["id"].nunique() == 513

validacao_sem_duplicados = df["id"].duplicated().sum() == 0

validacao_sem_ids_nulos = df["id"].isnull().sum() == 0


# ==========================================
# 8. RESUMO FINAL
# ==========================================

print("\nRESUMO DAS VALIDAÇÕES")
print("=" * 50)

print("513 registos:", validacao_registos)

print("Colunas esperadas presentes:", validacao_colunas)

print("513 IDs únicos:", validacao_ids_unicos)

print("Sem IDs duplicados:", validacao_sem_duplicados)

print("Sem IDs nulos:", validacao_sem_ids_nulos)


# ==========================================
# 9. RESULTADO
# ==========================================

if all([
    validacao_registos,
    validacao_colunas,
    validacao_ids_unicos,
    validacao_sem_duplicados,
    validacao_sem_ids_nulos
]):

    print("\nDATASET FINAL VALIDADO COM SUCESSO!")

else:

    print("\nO DATASET FINAL POSSUI PROBLEMAS.")