import ijson
from collections import defaultdict

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

IDS_PARA_INVESTIGAR = {
    "2270800-165",
    "2430953-280",
    "2438459-113",
    "2454495-174"
}

votacoes = defaultdict(list)

with open(CAMINHO_JSON, "rb") as ficheiro:
    registos = ijson.items(ficheiro, "dados.item")

    for registo in registos:
        id_votacao = registo.get("idVotacao")

        if id_votacao in IDS_PARA_INVESTIGAR:
            votacoes[id_votacao].append(registo)


for id_votacao, registos in votacoes.items():

    print("\n" + "=" * 80)
    print(f"VOTAÇÃO: {id_votacao}")
    print("=" * 80)

    registos_por_data = defaultdict(list)

    for registo in registos:
        data_hora = registo.get("dataHoraVoto", "")

        if data_hora:
            data = data_hora.split("T")[0]
            registos_por_data[data].append(registo)

    for data, votos in sorted(registos_por_data.items()):

        print(f"\nDATA: {data}")
        print(f"Total de registos: {len(votos)}")

        for registo in sorted(
            votos,
            key=lambda r: r.get("dataHoraVoto", "")
        ):

            deputado = registo.get("deputado_", {})

            print(
                f"{registo.get('dataHoraVoto')} | "
                f"{deputado.get('nome')} | "
                f"{deputado.get('siglaPartido')} | "
                f"{deputado.get('siglaUf')} | "
                f"Voto: {registo.get('voto')}"
            )