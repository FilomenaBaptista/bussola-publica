import pandas as pd

from src.database.connection import conectar_bd


CAMINHO_CSV = "data/processed/deputados_transformados.csv"


def carregar_deputados():

    df = pd.read_csv(CAMINHO_CSV)

    # Converter valores NaN para None, para o PostgreSQL
    df = df.astype(object).where(pd.notnull(df), None)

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
            url_foto,
            municipio_nascimento,
            uf_nascimento,
            escolaridade,
            condicao_eleitoral,
            situacao_parlamentar
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (id) DO UPDATE SET
            nome = EXCLUDED.nome,
            sigla_partido = EXCLUDED.sigla_partido,
            sigla_uf = EXCLUDED.sigla_uf,
            id_legislatura = EXCLUDED.id_legislatura,
            email = COALESCE(EXCLUDED.email, deputados.email),
            url_foto = EXCLUDED.url_foto,
            municipio_nascimento = EXCLUDED.municipio_nascimento,
            uf_nascimento = EXCLUDED.uf_nascimento,
            escolaridade = EXCLUDED.escolaridade,
            condicao_eleitoral = EXCLUDED.condicao_eleitoral,
            situacao_parlamentar = EXCLUDED.situacao_parlamentar;
    """

    dados = [
        (
            deputado["id"],
            deputado["nome"],
            deputado["partido"],
            deputado["uf"],
            deputado["legislatura"],
            deputado["email"],
            deputado["url_foto"],
            deputado["municipio_nascimento"],
            deputado["uf_nascimento"],
            deputado["escolaridade"],
            deputado["condicao_eleitoral"],
            deputado["situacao_parlamentar"]
        )
        for _, deputado in df.iterrows()
    ]

    cursor.executemany(query, dados)

    conexao.commit()

    print(f"Total de deputados carregados: {len(dados)}")

    cursor.close()
    conexao.close()


if __name__ == "__main__":
    carregar_deputados()