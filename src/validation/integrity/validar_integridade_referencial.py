import pandas as pd


# ==========================================
# 1. CARREGAR OS DATASETS
# ==========================================

ficheiro_analitico = "data/processed/deputados_analitico.csv"

ficheiro_enriquecido = "data/processed/deputados_enriquecido.csv"

df_analitico = pd.read_csv(ficheiro_analitico)

df_enriquecido = pd.read_csv(ficheiro_enriquecido)


# ==========================================
# 2. DIMENSÃO DOS DATASETS
# ==========================================

print("VALIDAÇÃO DA INTEGRIDADE REFERENCIAL")
print("=" * 50)

print("\nDATASET ANALÍTICO")
print("Registos:", len(df_analitico))

print("\nDATASET ENRIQUECIDO")
print("Registos:", len(df_enriquecido))


# ==========================================
# 3. VALIDAR IDs
# ==========================================

ids_analitico = set(df_analitico["id"])

ids_enriquecido = set(df_enriquecido["id"])


print("\nVALIDAÇÃO DOS IDs")

print("IDs no dataset analítico:", len(ids_analitico))

print("IDs no dataset enriquecido:", len(ids_enriquecido))


# ==========================================
# 4. IDENTIFICAR IDs EM COMUM
# ==========================================

ids_comuns = ids_analitico.intersection(ids_enriquecido)

print("\nIDs EM COMUM")
print("Total:", len(ids_comuns))


# ==========================================
# 5. IDENTIFICAR IDs AUSENTES
# ==========================================

ids_ausentes_enriquecido = (
    ids_analitico - ids_enriquecido
)

ids_extra_enriquecido = (
    ids_enriquecido - ids_analitico
)


print("\nIDs AUSENTES NO ENRIQUECIDO")
print("Total:", len(ids_ausentes_enriquecido))

print("\nIDs EXTRA NO ENRIQUECIDO")
print("Total:", len(ids_extra_enriquecido))


# ==========================================
# 6. RESULTADO DAS VALIDAÇÕES
# ==========================================

todos_ids_correspondem = (
    ids_analitico == ids_enriquecido
)

todos_ids_encontrados = (
    len(ids_comuns) == len(df_analitico)
)

sem_ids_ausentes = (
    len(ids_ausentes_enriquecido) == 0
)

sem_ids_extra = (
    len(ids_extra_enriquecido) == 0
)


# ==========================================
# 7. RESUMO
# ==========================================

print("\nRESUMO DAS VALIDAÇÕES")
print("=" * 50)

print("Todos os IDs correspondem:", todos_ids_correspondem)

print("Todos os IDs encontrados:", todos_ids_encontrados)

print("Sem IDs ausentes:", sem_ids_ausentes)

print("Sem IDs extra:", sem_ids_extra)


# ==========================================
# 8. RESULTADO FINAL
# ==========================================

if all([
    todos_ids_correspondem,
    todos_ids_encontrados,
    sem_ids_ausentes,
    sem_ids_extra
]):

    print("\nINTEGRIDADE REFERENCIAL VALIDADA!")

else:

    print("\nFORAM ENCONTRADAS DIFERENÇAS NOS IDs.")