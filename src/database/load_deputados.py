import pandas as pd

from src.database.connection import conectar_bd


CAMINHO_CSV = "data/processed/deputados.csv"


def carregar_deputados():

    df = pd.read_csv(CAMINHO_CSV)

    conexao = conectar_bd()

    cursor = conexao.cursor()

    query = """
        INSERT INTO deputados (
            id,
            nome,
            sigla_partido,
            sigla_uf,
            id_legislatura,
            email,
            url_foto
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (id) DO NOTHING
    """

    dados = [
        (
            deputado["id"],
            deputado["nome"],
            deputado["sigla_partido"],
            deputado["sigla_uf"],
            deputado["id_legislatura"],
            deputado["email"],
            deputado["url_foto"]
        )
        for _, deputado in df.iterrows()
    ]

    cursor.executemany(query, dados)

    conexao.commit()

    print(f"Total de deputados processados: {len(dados)}")

    cursor.close()
    conexao.close()


if __name__ == "__main__":

    carregar_deputados()