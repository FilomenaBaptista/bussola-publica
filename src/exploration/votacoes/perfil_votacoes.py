import ijson
from collections import defaultdict

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

# Estrutura para armazenar o perfil de cada votação
votacoes = defaultdict(lambda: {
    "total_votos": 0,
    "data": None
})

with open(CAMINHO_JSON, "rb") as ficheiro:
    for registo in ijson.items(ficheiro, "dados.item"):

        id_votacao = registo["idVotacao"]
        data = registo.get("dataHoraVoto")

        votacoes[id_votacao]["total_votos"] += 1

        if votacoes[id_votacao]["data"] is None:
            votacoes[id_votacao]["data"] = data

# Converter para lista
resultado = [
    {
        "id_votacao": id_votacao,
        "data": dados["data"],
        "total_votos": dados["total_votos"]
    }
    for id_votacao, dados in votacoes.items()
]

# Ordenar por participação
resultado_ordenado = sorted(
    resultado,
    key=lambda x: x["total_votos"],
    reverse=True
)

print("\nRESUMO DAS VOTAÇÕES")
print("--------------------------------")
print(f"Total de votações: {len(resultado)}")

print("\nTOP 10 VOTAÇÕES COM MAIOR PARTICIPAÇÃO")
print("--------------------------------")

for votacao in resultado_ordenado[:10]:
    print(
        f"ID: {votacao['id_votacao']} | "
        f"Data: {votacao['data']} | "
        f"Registos: {votacao['total_votos']}"
    )

print("\nTOP 10 VOTAÇÕES COM MENOR PARTICIPAÇÃO")
print("--------------------------------")

for votacao in resultado_ordenado[-10:]:
    print(
        f"ID: {votacao['id_votacao']} | "
        f"Data: {votacao['data']} | "
        f"Registos: {votacao['total_votos']}"
    )