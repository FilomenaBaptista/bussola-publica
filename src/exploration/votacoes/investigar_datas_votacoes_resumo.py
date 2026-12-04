
import ijson
from collections import defaultdict, Counter

ficheiro = "data/raw/votacoes/votacoesVotos_2025.json"

votacoes_alvo = {
    "2430953-280"
}

resumo = {
    id_votacao: defaultdict(lambda: {
        "total": 0,
        "deputados": set(),
        "votos": Counter(),
        "horas": []
    })
    for id_votacao in votacoes_alvo
}

# Leitura do JSON por streaming
with open(ficheiro, "rb") as f:
    for registo in ijson.items(f, "dados.item"):

        id_votacao = registo.get("idVotacao")

        if id_votacao not in votacoes_alvo:
            continue

        data_hora = registo.get("dataHoraVoto", "")
        data = data_hora[:10]

        deputado = registo.get("deputado_", {})
        id_deputado = deputado.get("id")

        voto = registo.get("voto", "")

        grupo = resumo[id_votacao][data]

        grupo["total"] += 1

        if id_deputado is not None:
            grupo["deputados"].add(id_deputado)

        grupo["votos"][voto] += 1

        if data_hora:
            grupo["horas"].append(data_hora)


# Apresentação dos resultados
for id_votacao, datas in resumo.items():

    print("\n" + "=" * 60)
    print(f"VOTAÇÃO: {id_votacao}")

    if not datas:
        print("Nenhum registo encontrado.")
        continue

    for data, info in sorted(datas.items()):

        horas = sorted(info["horas"])

        print(f"\nDATA: {data}")
        print(f"Total de registos: {info['total']}")
        print(f"Deputados distintos: {len(info['deputados'])}")
        print(f"Primeiro registo: {horas[0] if horas else 'N/A'}")
        print(f"Último registo: {horas[-1] if horas else 'N/A'}")

        print("Distribuição dos votos:")
        for tipo, quantidade in info["votos"].most_common():
            print(f"  {repr(tipo)}: {quantidade}")

    # Verificar deputados que aparecem nas duas datas
    if len(datas) > 1:
        datas_ordenadas = sorted(datas.keys())

        deputados_comuns = (
            datas[datas_ordenadas[0]]["deputados"]
            & datas[datas_ordenadas[1]]["deputados"]
        )

        print(
            "\nDeputados presentes nas duas datas:",
            len(deputados_comuns)
        )
