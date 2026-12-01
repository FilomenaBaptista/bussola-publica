import requests
from collections import Counter

url = "https://dadosabertos.camara.leg.br/api/v2/deputados"

resposta = requests.get(url)

dados = resposta.json()

deputados = dados["dados"]

print(type(deputados))

print(type(deputados[0]))

print(deputados[0])

for deputado in deputados:
    print("Nome:", deputado["nome"])
    print("Partido:", deputado["siglaPartido"])
    print("Estado:", deputado["siglaUf"])
    print("----------------------")

nomes = [deputado["nome"] for deputado in deputados]

print(nomes)