
import pandas as pd

from src.database.connection import conectar_bd


ARQUIVO = "data/processed/votacao_proposicao.csv"

TIPOS_PERMITIDOS = {"AFETADA", "OBJETO_POSSIVEL"}


def carregar_relacoes():

    # 1. Ler o CSV
    df = pd.read_csv(
        ARQUIVO,
        dtype={
            "id_votacao": "string",
            "id_proposicao": "Int64",
            "tipo_relacao": "string"
        }
    )

    # 2. Validar os dados
    if df.isnull().any().any():
        raise ValueError("Existem valores nulos no CSV.")

    if df.duplicated(
        subset=["id_votacao", "id_proposicao", "tipo_relacao"]
    ).any():
        raise ValueError("Existem relações duplicadas.")

    tipos_encontrados = set(df["tipo_relacao"].unique())

    if not tipos_encontrados.issubset(TIPOS_PERMITIDOS):
        raise ValueError(
            f"Tipos de relação inválidos: "
            f"{tipos_encontrados - TIPOS_PERMITIDOS}"
        )

    conexao = conectar_bd()
    cursor = conexao.cursor()

    try:
        # 3. Obter os IDs existentes no PostgreSQL
        cursor.execute("SELECT id_votacao FROM votacoes")
        ids_votacoes_bd = {linha[0] for linha in cursor.fetchall()}

        cursor.execute("SELECT id_proposicao FROM proposicoes")
        ids_proposicoes_bd = {linha[0] for linha in cursor.fetchall()}

        # 4. Verificar integridade referencial
        ids_votacoes_csv = set(df["id_votacao"])
        ids_proposicoes_csv = set(df["id_proposicao"])

        votacoes_em_falta = ids_votacoes_csv - ids_votacoes_bd
        proposicoes_em_falta = ids_proposicoes_csv - ids_proposicoes_bd

        if votacoes_em_falta or proposicoes_em_falta:
            raise ValueError(
                f"Votações em falta: {len(votacoes_em_falta)}; "
                f"Proposições em falta: {len(proposicoes_em_falta)}"
            )

        print("Integridade referencial confirmada.")
        print(f"Votações relacionadas: {len(ids_votacoes_csv)}")
        print(f"Proposições relacionadas: {len(ids_proposicoes_csv)}")

        # 5. Verificar se a tabela está vazia
        cursor.execute(
            "SELECT COUNT(*) FROM votacao_proposicao"
        )
        total_existente = cursor.fetchone()[0]

        if total_existente > 0:
            raise Exception(
                f"A tabela já contém {total_existente} relações. "
                "Carga cancelada."
            )

        # 6. Preparar os registos
        registos = [
            (row.id_votacao, int(row.id_proposicao), row.tipo_relacao)
            for row in df.itertuples(index=False)
        ]

        # 7. Inserir as relações
        query = """
            INSERT INTO votacao_proposicao
                (id_votacao, id_proposicao, tipo_relacao)
            VALUES (%s, %s, %s)
        """

        cursor.executemany(query, registos)

        conexao.commit()

        print("\nLOAD DAS RELAÇÕES CONCLUÍDO")
        print(f"Registos preparados: {len(registos)}")
        print(f"Registos inseridos: {cursor.rowcount}")

    except Exception as erro:
        conexao.rollback()
        print("ERRO NO LOAD:", erro)

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    carregar_relacoes()
