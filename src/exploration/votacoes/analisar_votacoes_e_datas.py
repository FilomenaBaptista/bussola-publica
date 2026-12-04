import ijson
from collections import defaultdict

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

contagem_por_votacao = defaultdict(int)
datas_por_votacao = defaultdict(set)

with open(CAMINHO_JSON, "rb") as ficheiro:
    registos = ijson.items(ficheiro, "dados.item")

    for registo in registos:
        id_votacao = registo.get("idVotacao")
        data_hora = registo.get("dataHoraVoto")

        contagem_por_votacao[id_votacao] += 1
        datas_por_votacao[id_votacao].add(data_hora)

# Estatísticas
total_votacoes = len(contagem_por_votacao)

votacoes_com_varios_votos = sum(
    1
    for quantidade in contagem_por_votacao.values()
    if quantidade > 1
)

votacoes_com_data_consistente = sum(
    1
    for datas in datas_por_votacao.values()
    if len(datas) == 1
)

votacoes_com_datas_diferentes = {
    id_votacao: datas
    for id_votacao, datas in datas_por_votacao.items()
    if len(datas) > 1
}

print("ANÁLISE DAS VOTAÇÕES")
print("=" * 50)

print(f"Total de votações distintas: {total_votacoes}")
print(f"Votações com vários registos de voto: {votacoes_com_varios_votos}")
print(f"Votações com data consistente: {votacoes_com_data_consistente}")
print(f"Votações com datas diferentes: {len(votacoes_com_datas_diferentes)}")

print("\nDISTRIBUIÇÃO DOS REGISTOS POR VOTAÇÃO")
print("=" * 50)

print(f"Menor número de votos numa votação: {min(contagem_por_votacao.values())}")
print(f"Maior número de votos numa votação: {max(contagem_por_votacao.values())}")

print("\n5 VOTAÇÕES COM MAIS REGISTOS")
print("=" * 50)

for id_votacao, quantidade in sorted(
    contagem_por_votacao.items(),
    key=lambda item: item[1],
    reverse=True
)[:5]:
    print(f"{id_votacao}: {quantidade} registos")

print("\nVOTAÇÕES COM DATAS DIFERENTES")
print("=" * 50)

for id_votacao, datas in list(votacoes_com_datas_diferentes.items())[:10]:
    print(f"\nVotação: {id_votacao}")
    for data in sorted(datas):
        print(f"  - {data}")