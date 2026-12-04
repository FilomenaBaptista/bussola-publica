import pandas as pd


# ==========================================
# 1. CARREGAR OS DATASETS
# ==========================================

ficheiro_analitico = "data/processed/deputados_analitico.csv"

ficheiro_enriquecido = "data/processed/deputados_enriquecido.csv"

df_analitico = pd.read_csv(ficheiro_analitico)

df_enriquecido = pd.read_csv(ficheiro_enriquecido)


# ==========================================
# 2. VALIDAR A CHAVE DE RELACIONAMENTO
# ==========================================

print("RELACIONAMENTO DOS DATASETS")
print("=" * 50)

print("\nDataset analítico:", len(df_analitico), "registos")

print("Dataset enriquecido:", len(df_enriquecido), "registos")


# Verificar duplicados na chave
duplicados_analitico = df_analitico["id"].duplicated().sum()

duplicados_enriquecido = df_enriquecido["id"].duplicated().sum()

print("\nIDs duplicados no analítico:", duplicados_analitico)

print("IDs duplicados no enriquecido:", duplicados_enriquecido)


# ==========================================
# 3. REALIZAR O MERGE
# ==========================================

df_final = pd.merge(
    df_analitico,
    df_enriquecido,
    on="id",
    how="left",
    validate="one_to_one"
)


# ==========================================
# 4. ORGANIZAR O DATASET
# ==========================================

df_final = df_final.reset_index(drop=True)


# ==========================================
# 5. VALIDAR RESULTADO DO MERGE
# ==========================================

print("\nRESULTADO DO JOIN")
print("=" * 50)

print("Total de registos:", len(df_final))

print("Total de colunas:", len(df_final.columns))

print("\nCOLUNAS DO DATASET FINAL:")

print(list(df_final.columns))


# ==========================================
# 6. VALIDAR REGISTOS
# ==========================================

validacao_linhas = len(df_final) == len(df_analitico)

validacao_ids = df_final["id"].nunique() == len(df_analitico)

print("\nVALIDAÇÕES")

print("Mantém os 513 deputados:", validacao_linhas)

print("IDs únicos no dataset final:", validacao_ids)


# ==========================================
# 7. VERIFICAR VALORES NULOS
# ==========================================

print("\nVALORES NULOS POR COLUNA")

print(df_final.isnull().sum())


# ==========================================
# 8. EXPORTAR DATASET FINAL
# ==========================================

ficheiro_saida = "data/processed/deputados_final.csv"

df_final.to_csv(
    ficheiro_saida,
    index=False,
    encoding="utf-8"
)


# ==========================================
# 9. RESUMO FINAL
# ==========================================

print("\nRESUMO FINAL")
print("=" * 50)

print("Dataset analítico:", len(df_analitico))

print("Dataset enriquecido:", len(df_enriquecido))

print("Dataset final:", len(df_final))

print("Total de colunas:", len(df_final.columns))


if validacao_linhas and validacao_ids:

    print("\nJOIN REALIZADO COM SUCESSO!")

else:

    print("\nJOIN REALIZADO, MAS EXISTEM PROBLEMAS NA VALIDAÇÃO.")


print("\nFicheiro criado:")
print(ficheiro_saida)


# ==========================================
# 10. VISUALIZAR PRIMEIRAS LINHAS
# ==========================================

print("\nPRIMEIRAS 5 LINHAS DO DATASET FINAL")

print(df_final.head())