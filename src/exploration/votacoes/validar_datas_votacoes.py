import ijson
from collections import defaultdict

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

datas_por_votacao = defaultdict(set)
horas_por_votacao = defaultdict(list)

with open(CAMINHO_JSON, "rb") as ficheiro:
    registos = ijson.items(ficheiro, "dados.item")

    for registo in registos:
        id_votacao = registo.get("idVotacao")
        data_hora = registo.get("dataHoraVoto")

        if data_hora:
            data = data_hora.split("T")[0]
            hora = data_hora.split("T")[1]

            datas_por_votacao[id_votacao].add(data)
            horas_por_votacao[id_votacao].append(hora)

total_votacoes = len(datas_por_votacao)

votacoes_com_data_unica = sum(
    1
    for datas in datas_por_votacao.values()
    if len(datas) == 1
)

votacoes_com_datas_diferentes = {
    id_votacao: datas
    for id_votacao, datas in datas_por_votacao.items()
    if len(datas) > 1
}

print("VALIDAÇÃO DAS DATAS DAS VOTAÇÕES")
print("=" * 50)

print(f"Total de votações: {total_votacoes}")
print(f"Votações com uma única data: {votacoes_com_data_unica}")
print(f"Votações com datas diferentes: {len(votacoes_com_datas_diferentes)}")

print("\nEXEMPLOS DE VOTAÇÕES")
print("=" * 50)

for id_votacao, datas in list(datas_por_votacao.items())[:5]:
    horas = horas_por_votacao[id_votacao]

    print(f"\nVotação: {id_votacao}")
    print(f"Data(s): {sorted(datas)}")
    print(f"Primeira hora: {min(horas)}")
    print(f"Última hora: {max(horas)}")
    print(f"Total de registos: {len(horas)}")

if votacoes_com_datas_diferentes:
    print("\nVOTAÇÕES COM MAIS DE UMA DATA")
    print("=" * 50)

    for id_votacao, datas in list(
        votacoes_com_datas_diferentes.items()
    )[:10]:
        print(f"{id_votacao}: {sorted(datas)}")