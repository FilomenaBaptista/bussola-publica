
import pandas as pd

from src.database.connection import conectar_bd


ARQUIVO = "data/processed/proposicoes_transformadas.csv"

COLUNAS = [
    "id_proposicao",
    "uri",
    "sigla_tipo",
    "codigo_tipo",
    "numero",
    "ano",
    "ementa",
    "data_apresentacao"
]


def carregar_proposicoes():

    # 1. Ler o CSV com os tipos adequados
    df = pd.read_csv(
        ARQUIVO,
        dtype={
            "id_proposicao": "Int64",
            "codigo_tipo": "Int64",
            "numero": "Int64",
            "ano": "Int64"
        }
    )

    # 2. Validar os identificadores
    if df["id_proposicao"].isna().any():
        raise ValueError("Existem IDs de proposições nulos.")

    if df["id_proposicao"].duplicated().any():
        raise ValueError("Existem IDs de proposições duplicados.")

    # 3. Converter data de apresentação
    df["data_apresentacao"] = pd.to_datetime(
        df["data_apresentacao"],
        errors="raise"
    ).dt.date

    # 4. Preparar valores para PostgreSQL
    df = df[COLUNAS]
    df = df.astype(object).where(pd.notna(df), None)

    registos = list(
        df.itertuples(index=False, name=None)
    )

    conexao = conectar_bd()

    try:
        cursor = conexao.cursor()

        # 5. Verificar se a tabela está vazia
        cursor.execute(
            "SELECT COUNT(*) FROM proposicoes"
        )

        total_existente = cursor.fetchone()[0]

        if total_existente > 0:
            raise Exception(
                f"A tabela proposicoes já contém "
                f"{total_existente} registos. Carga cancelada."
            )

        # 6. Preparar INSERT
        placeholders = ", ".join(["%s"] * len(COLUNAS))
        colunas_sql = ", ".join(COLUNAS)

        query = f"""
            INSERT INTO proposicoes ({colunas_sql})
            VALUES ({placeholders})
        """

        # 7. Executar LOAD
        cursor.executemany(query, registos)

        conexao.commit()

        print("LOAD DAS PROPOSIÇÕES CONCLUÍDO")
        print(f"Registos preparados: {len(registos)}")
        print(f"Registos inseridos: {cursor.rowcount}")

    except Exception as erro:
        conexao.rollback()
        print("ERRO NO LOAD:", erro)

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    carregar_proposicoes()
