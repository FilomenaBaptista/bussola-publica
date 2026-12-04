import pandas as pd


# ==========================================
# 1. CARREGAR O DATASET
# ==========================================

ficheiro = "data/processed/deputados_enriquecido.csv"

df = pd.read_csv(ficheiro)


# ==========================================
# 2. DEFINIR COLUNAS ESPERADAS
# ==========================================

colunas_esperadas = [
    "id",
    "municipio_nascimento",
    "uf_nascimento",
    "escolaridade",
    "condicao_eleitoral",
    "situacao_parlamentar"
]


# ==========================================
# 3. VALIDAR DIMENSÃO
# ==========================================

total_registos = len(df)

print("VALIDAÇÃO DO DATASET ENRIQUECIDO")
print("=" * 50)

print("\nDIMENSÃO")
print("Total de registos:", total_registos)
print("Total de colunas:", len(df.columns))


# ==========================================
# 4. VALIDAR COLUNAS
# ==========================================

colunas_existentes = list(df.columns)

colunas_em_falta = [
    coluna
    for coluna in colunas_esperadas
    if coluna not in colunas_existentes
]

print("\nVALIDAÇÃO DAS COLUNAS")
print("Colunas esperadas:", colunas_esperadas)
print("Colunas existentes:", colunas_existentes)
print("Colunas em falta:", colunas_em_falta)


# ==========================================
# 5. VALIDAR IDs
# ==========================================

print("\nVALIDAÇÃO DOS IDs")

print("IDs únicos:", df["id"].nunique())

print("IDs duplicados:", df["id"].duplicated().sum())

print("IDs nulos:", df["id"].isnull().sum())


# ==========================================
# 6. VALIDAR VALORES NULOS
# ==========================================

print("\nVALORES NULOS POR COLUNA")

print(df.isnull().sum())


# ==========================================
# 7. VALIDAR DUPLICADOS
# ==========================================

duplicados = df[df["id"].duplicated(keep=False)]

print("\nREGISTOS COM IDs DUPLICADOS")

if duplicados.empty:
    print("Não existem IDs duplicados.")
else:
    print(duplicados)


# ==========================================
# 8. VALIDAR RESULTADOS
# ==========================================

validacao_total = total_registos == 513

validacao_ids_unicos = df["id"].nunique() == total_registos

validacao_ids_duplicados = df["id"].duplicated().sum() == 0

validacao_ids_nulos = df["id"].isnull().sum() == 0

validacao_colunas = len(colunas_em_falta) == 0


# ==========================================
# 9. RESUMO FINAL
# ==========================================

print("\nRESUMO DAS VALIDAÇÕES")
print("=" * 50)

print("Total de 513 registos:", validacao_total)

print("IDs únicos:", validacao_ids_unicos)

print("Sem IDs duplicados:", validacao_ids_duplicados)

print("Sem IDs nulos:", validacao_ids_nulos)

print("Todas as colunas presentes:", validacao_colunas)


# ==========================================
# 10. RESULTADO FINAL
# ==========================================

if all([
    validacao_total,
    validacao_ids_unicos,
    validacao_ids_duplicados,
    validacao_ids_nulos,
    validacao_colunas
]):

    print("\nVALIDAÇÃO CONCLUÍDA COM SUCESSO!")

else:

    print("\nVALIDAÇÃO CONCLUÍDA COM PROBLEMAS.")