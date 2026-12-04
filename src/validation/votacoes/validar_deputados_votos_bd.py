
import pandas as pd
from pathlib import Path

from src.database.connection import conectar_bd

# ==================================================
# 1. LER OS DEPUTADOS PRESENTES NOS VOTOS
# ==================================================

arquivo = Path("data/processed/votos_deputados_2025.csv")

df_votos = pd.read_csv(
    arquivo,
    dtype={"id_deputado": str}
)

ids_deputados_votos = set(
    df_votos["id_deputado"].dropna().unique()
)

# ==================================================
# 2. CONSULTAR OS DEPUTADOS NO POSTGRESQL
# ==================================================

conexao = conectar_bd()

try:
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id
        FROM deputados
    """)

    resultados = cursor.fetchall()

    ids_deputados_bd = {
        str(registo[0])
        for registo in resultados
    }

finally:
    cursor.close()
    conexao.close()

# ==================================================
# 3. COMPARAR OS IDENTIFICADORES
# ==================================================

deputados_na_bd = (
    ids_deputados_votos & ids_deputados_bd
)

deputados_fora_bd = (
    ids_deputados_votos - ids_deputados_bd
)

deputados_sem_votos = (
    ids_deputados_bd - ids_deputados_votos
)


# ==================================================
# 4. APRESENTAR RESULTADOS
# ==================================================

print("\nVALIDAÇÃO DOS DEPUTADOS — VOTOS VS POSTGRESQL")
print("=" * 55)

print("\nQUANTIDADES")
print("Deputados distintos nos votos:", len(ids_deputados_votos))
print("Deputados distintos na BD:", len(ids_deputados_bd))
print("Deputados correspondentes:", len(deputados_na_bd))

print("\nDIVERGÊNCIAS")
print("Deputados dos votos ausentes na BD:", len(deputados_fora_bd))
print("Deputados da BD sem votos:", len(deputados_sem_votos))

print("\nTODOS OS IDs DOS DEPUTADOS AUSENTES NA BD:")
for deputado_id in sorted(deputados_fora_bd):
    print(deputado_id)

print("\nTODOS OS IDs DOS DEPUTADOS DA BD SEM VOTOS:")
for deputado_id in sorted(deputados_sem_votos):
    print(deputado_id)

print("\nVALIDAÇÃO CONCLUÍDA")
