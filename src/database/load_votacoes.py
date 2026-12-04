
import pandas as pd

from src.database.connection import conectar_bd


ARQUIVO = "data/processed/votacoes_transformadas.csv"

COLUNAS = [
    "id_votacao",
    "uri",
    "data",
    "data_hora_registro",
    "sigla_orgao",
    "id_orgao",
    "uri_orgao",
    "id_evento",
    "uri_evento",
    "descricao",
    "aprovacao",
    "descricao_abertura",
    "data_hora_abertura"
]


def carregar_votacoes():

    # 1. Ler o CSV com os tipos adequados
    df = pd.read_csv(
        ARQUIVO,
        dtype={
            "id_votacao": "string",
            "id_orgao": "Int64",
            "id_evento": "Int64",
            "aprovacao": "Int64"
        }
    )

    # 2. Converter datas
    df["data"] = pd.to_datetime(
        df["data"], errors="raise"
    ).dt.date

    df["data_hora_registro"] = pd.to_datetime(
        df["data_hora_registro"], errors="raise"
    )

    df["data_hora_abertura"] = pd.to_datetime(
        df["data_hora_abertura"], errors="coerce"
    )

    # 3. Preparar valores para o PostgreSQL
    df = df[COLUNAS]
    df = df.astype(object).where(pd.notna(df), None)

    registos = [
        tuple(
            valor.item() if hasattr(valor, "item") else valor
            for valor in linha
        )
        for linha in df.itertuples(index=False, name=None)
    ]

    conexao = conectar_bd()

    try:
        cursor = conexao.cursor()

        # 4. Evitar duplicar uma carga já existente
        cursor.execute("SELECT COUNT(*) FROM votacoes")
        total_existente = cursor.fetchone()[0]

        if total_existente > 0:
            raise Exception(
                f"A tabela votacoes já contém {total_existente} registos. "
                "Carga cancelada."
            )

        # 5. Inserir os dados
        placeholders = ", ".join(["%s"] * len(COLUNAS))

        colunas_sql = ", ".join(COLUNAS)

        query = f"""
            INSERT INTO votacoes ({colunas_sql})
            VALUES ({placeholders})
        """

        cursor.executemany(query, registos)

        conexao.commit()

        print("LOAD DAS VOTAÇÕES CONCLUÍDO")
        print(f"Registos preparados: {len(registos)}")
        print(f"Registos inseridos: {cursor.rowcount}")

    except Exception as erro:
        conexao.rollback()
        print("ERRO NO LOAD:", erro)

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    carregar_votacoes()
