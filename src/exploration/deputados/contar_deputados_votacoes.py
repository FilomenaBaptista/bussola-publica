import ijson

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

deputados = set()

with open(CAMINHO_JSON, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):
        id_deputado = registo["deputado_"]["id"]
        deputados.add(id_deputado)

print(f"Total de deputados distintos nas votações: {len(deputados)}")