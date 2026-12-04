
import ijson

from collections import Counter
from src.database.connection import conectar_bd


FICHEIRO_VOTACOES = "data/raw/votacoes/votacoesVotos_2025.json"


def obter_ids_deputados_bd():

    conexao = conectar_bd()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT id
            FROM deputados
        """)

        resultados = cursor.fetchall()

        ids = {registo[0] for registo in resultados}

        cursor.close()

        return ids

    finally:
        conexao.close()


def obter_ids_deputados_votacoes():

    ids = set()

    with open(FICHEIRO_VOTACOES, "rb") as ficheiro:

        for registo in ijson.items(ficheiro, "dados.item"):

            deputado = registo.get("deputado_", {})

            id_deputado = deputado.get("id")

            if id_deputado is not None:
                ids.add(id_deputado)

    return ids


def validar_integridade():

    print("\nA obter IDs da base de dados...")
    ids_bd = obter_ids_deputados_bd()

    print("A obter IDs do ficheiro de votações...")
    ids_votacoes = obter_ids_deputados_votacoes()

    comuns = ids_bd & ids_votacoes
    apenas_bd = ids_bd - ids_votacoes
    apenas_votacoes = ids_votacoes - ids_bd
    todos = ids_bd | ids_votacoes

    print("\n" + "=" * 50)
    print("RELATÓRIO DE INTEGRIDADE REFERENCIAL")
    print("=" * 50)

    print(f"\nDeputados na BD: {len(ids_bd)}")
    print(f"Deputados nas votações: {len(ids_votacoes)}")
    print(f"IDs comuns: {len(comuns)}")
    print(f"Apenas na BD: {len(apenas_bd)}")
    print(f"Apenas nas votações: {len(apenas_votacoes)}")
    print(f"Total de IDs distintos: {len(todos)}")

    print("\nIDs presentes apenas nas votações:")

    for id_deputado in sorted(apenas_votacoes):
        print(id_deputado)

    print("\nIDs presentes apenas na BD:")

    for id_deputado in sorted(apenas_bd):
        print(id_deputado)


if __name__ == "__main__":
    validar_integridade()


