
import pandas as pd

from src.database.connection import conectar_bd


ARQUIVO = "data/processed/votos_deputados_2025.csv"

COLUNAS = [
    "id_votacao",
    "id_deputado",
    "data_hora_voto",
    "nome_deputado",
    "partido_no_momento",
    "uf_no_momento",
    "id_legislatura",
    "voto_original"
]


def carregar_votos():

    # 1. Ler o CSV
    df = pd.read_csv(
        ARQUIVO,
        dtype={
            "id_votacao": "string",
            "id_deputado": "Int64",
            "id_legislatura": "Int64",
            "uf_no_momento": "string",
            "voto_original": "string"
        }
    )

    # 2. Validar campos obrigatórios
    obrigatorios = [
        "id_votacao",
        "id_deputado",
        "id_legislatura",
        "data_hora_voto"
    ]

    if df[obrigatorios].isna().any().any():
        raise ValueError("Existem valores nulos nos campos obrigatórios.")

    # 3. Validar chave composta
    if df.duplicated(
        subset=["id_votacao", "id_deputado"]
    ).any():
        raise ValueError("Existem votos duplicados.")

    # 4. Converter data e hora
    df["data_hora_voto"] = pd.to_datetime(
        df["data_hora_voto"],
        errors="raise"
    )

    # 5. Seleccionar apenas colunas existentes na tabela
    df = df[COLUNAS]

    # Preservar os 421 votos sem informação como NULL
    df = df.astype(object).where(pd.notna(df), None)

    registos = list(
        df.itertuples(index=False, name=None)
    )

    conexao = conectar_bd()
    cursor = conexao.cursor()

    try:

        # 6. Verificar IDs das votações
        cursor.execute("SELECT id_votacao FROM votacoes")
        ids_votacoes_bd = {
            linha[0] for linha in cursor.fetchall()
        }

        ids_votacoes_csv = set(df["id_votacao"])

        votacoes_em_falta = (
            ids_votacoes_csv - ids_votacoes_bd
        )

        # 7. Verificar IDs dos deputados
        cursor.execute("SELECT id FROM deputados")
        ids_deputados_bd = {
            linha[0] for linha in cursor.fetchall()
        }

        ids_deputados_csv = set(df["id_deputado"])

        deputados_em_falta = (
            ids_deputados_csv - ids_deputados_bd
        )

        # 8. Verificar legislaturas
        cursor.execute(
            "SELECT id_legislatura FROM legislaturas"
        )

        legislaturas_bd = {
            linha[0] for linha in cursor.fetchall()
        }

        legislaturas_csv = set(df["id_legislatura"])

        legislaturas_em_falta = (
            legislaturas_csv - legislaturas_bd
        )

        if (
            votacoes_em_falta
            or deputados_em_falta
            or legislaturas_em_falta
        ):
            raise ValueError(
                f"Votações em falta: {len(votacoes_em_falta)}; "
                f"Deputados em falta: {len(deputados_em_falta)}; "
                f"Legislaturas em falta: {len(legislaturas_em_falta)}"
            )

        print("INTEGRIDADE REFERENCIAL CONFIRMADA")
        print(f"Votações encontradas: {len(ids_votacoes_csv)}")
        print(f"Deputados encontrados: {len(ids_deputados_csv)}")
        print(f"Legislaturas encontradas: {len(legislaturas_csv)}")

        # 9. Verificar se a tabela está vazia
        cursor.execute("SELECT COUNT(*) FROM votos")
        total_existente = cursor.fetchone()[0]

        if total_existente > 0:
            raise Exception(
                f"A tabela votos já contém {total_existente} registos. "
                "Carga cancelada."
            )

        # 10. Inserir os votos
        placeholders = ", ".join(["%s"] * len(COLUNAS))
        colunas_sql = ", ".join(COLUNAS)

        query = f"""
            INSERT INTO votos ({colunas_sql})
            VALUES ({placeholders})
        """

        cursor.executemany(query, registos)

        conexao.commit()

        print("\nLOAD DOS VOTOS CONCLUÍDO")
        print(f"Registos preparados: {len(registos)}")
        print(f"Registos inseridos: {cursor.rowcount}")

    except Exception as erro:
        conexao.rollback()
        print("ERRO NO LOAD:", erro)

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    carregar_votos()
