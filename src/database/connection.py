import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()


def conectar_bd():

    conexao = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return conexao


if __name__ == "__main__":

    try:
        conexao = conectar_bd()

        print("Conexão estabelecida com sucesso! 🐘")

        conexao.close()

        print("Conexão encerrada.")

    except Exception as erro:

        print("Erro ao conectar à base de dados:")
        print(erro)