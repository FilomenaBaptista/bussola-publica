import ijson
from collections import Counter

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

contagem_votos = Counter()
valores_originais = set()

with open(CAMINHO_JSON, "rb") as ficheiro:
    registos = ijson.items(ficheiro, "dados.item")

    for registo in registos:
        voto = registo.get("voto")

        valores_originais.add(repr(voto))

        if voto is None:
            contagem_votos["None"] += 1
        elif voto.strip() == "":
            contagem_votos["VAZIO"] += 1
        else:
            contagem_votos[voto.strip()] += 1

print("VALORES ORIGINAIS ENCONTRADOS")
print("=" * 40)

for valor in sorted(valores_originais):
    print(valor)

print("\nCONTAGEM DOS VALORES NORMALIZADOS")
print("=" * 40)

for voto, quantidade in contagem_votos.most_common():
    print(f"{voto}: {quantidade}")

print("\nTOTAL DE REGISTOS:", sum(contagem_votos.values()))