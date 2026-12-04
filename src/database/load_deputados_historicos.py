
import pandas as pd
from pathlib import Path

from src.database.connection import conectar_bd

# =====================================================
# CONFIGURAÇÕES
# =====================================================

ARQUIVO = Path("data/processed/deputados_historicos.csv")

COLUNAS = [
    "id",
    "nome",
    "sigla_partido",
    "sigla_uf",
    "id_legislatura",
    "email",
    "url_foto",
    "municipio_nascimento",
    "uf_nascimento",
    "escolaridade",
    "condicao_eleitoral",
    "situacao_parlamentar"
]

# =====================================================
# LEITURA DOS DADOS
# =====================================================

df = pd.read_csv(ARQUIVO)

df = df[COLUNAS]

# Converter NaN para None, compatível com PostgreSQL
df = df.astype(object).where(pd.notna(df), None)

registos = list(df.itertuples(index=False, name=None))

if len(registos) != 52:
    raise ValueError(
        f"Esperados 52 registos, encontrados {len(registos)}."
    )

# =====================================================
# LOAD NO POSTGRESQL
# =====================================================

conexao = conectar_bd()

try:
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM deputados
        WHERE id = ANY(%s)
    """, ([registo[0] for registo in registos],))

    conflitos = cursor.fetchone()[0]

    if conflitos > 0:
        raise ValueError(
            f"Foram encontrados {conflitos} IDs já existentes. "
            "Carga cancelada."
        )

    consulta = """
        INSERT INTO deputados (
            id,
            nome,
            sigla_partido,
            sigla_uf,
            id_legislatura,
            email,
            url_foto,
            municipio_nascimento,
            uf_nascimento,
            escolaridade,
            condicao_eleitoral,
            situacao_parlamentar
        )
        VALUES (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s
        )
        ON CONFLICT (id) DO NOTHING
    """

    cursor.executemany(consulta, registos)

    inseridos = cursor.rowcount

    conexao.commit()

    print("\nLOAD DOS DEPUTADOS CONCLUÍDO")
    print("=" * 50)
    print("Registos preparados:", len(registos))
    print("Registos inseridos:", inseridos)
    print("Conflitos identificados:", conflitos)

except Exception as erro:
    conexao.rollback()
    print("\nERRO NO LOAD")
    print(erro)
    raise

finally:
    cursor.close()
    conexao.close()
