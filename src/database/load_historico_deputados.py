
import pandas as pd
from pathlib import Path

from src.database.connection import conectar_bd

ARQUIVO = Path("data/processed/historico_deputados.csv")

COLUNAS = [
    "id_deputado",
    "id_legislatura",
    "nome",
    "nome_eleitoral",
    "data_hora",
    "sigla_partido",
    "uri_partido",
    "sigla_uf",
    "email",
    "url_foto",
    "situacao",
    "condicao_eleitoral",
    "descricao_status"
]

df = pd.read_csv(ARQUIVO)

df = df[COLUNAS]

df["data_hora"] = pd.to_datetime(
    df["data_hora"],
    errors="raise"
)

df = df.astype(object).where(pd.notna(df), None)

registos = list(df.itertuples(index=False, name=None))

if len(registos) != 732:
    raise ValueError(
        f"Esperados 732 eventos, encontrados {len(registos)}."
    )

conexao = conectar_bd()

try:
    cursor = conexao.cursor()

    # Confirmar se os deputados existem
    cursor.execute("""
        SELECT COUNT(*)
        FROM deputados
        WHERE id = ANY(%s)
    """, (list(df["id_deputado"].unique()),))

    deputados_encontrados = cursor.fetchone()[0]

    if deputados_encontrados != 52:
        raise ValueError(
            f"Esperados 52 deputados encontrados, "
            f"mas foram encontrados {deputados_encontrados}."
        )

    # Evitar duplicação de uma carga já efectuada
    cursor.execute("""
        SELECT COUNT(*)
        FROM historico_deputados
        WHERE id_deputado = ANY(%s)
    """, (list(df["id_deputado"].unique()),))

    historicos_existentes = cursor.fetchone()[0]

    if historicos_existentes > 0:
        raise ValueError(
            f"Já existem {historicos_existentes} eventos "
            "para estes deputados. Carga cancelada."
        )

    consulta = """
        INSERT INTO historico_deputados (
            id_deputado,
            id_legislatura,
            nome,
            nome_eleitoral,
            data_hora,
            sigla_partido,
            uri_partido,
            sigla_uf,
            email,
            url_foto,
            situacao,
            condicao_eleitoral,
            descricao_status
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s
        )
    """

    cursor.executemany(consulta, registos)

    conexao.commit()

    print("\nLOAD DOS HISTÓRICOS CONCLUÍDO")
    print("Eventos preparados:", len(registos))
    print("Eventos inseridos:", cursor.rowcount)

except Exception as erro:
    conexao.rollback()
    print("\nERRO NO LOAD:", erro)
    raise

finally:
    cursor.close()
    conexao.close()
