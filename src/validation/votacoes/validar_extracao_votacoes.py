
import json
from pathlib import Path

# Configuração
PASTA_ORIGEM = Path("data/raw/votacoes/detalhes")

ficheiros = [
    f for f in PASTA_ORIGEM.glob("*.json")
    if f.name != "falhas_extracao.json"
]

total_validos = 0
total_invalidos = 0
ids_encontrados = set()
erros = []

for ficheiro in ficheiros:
    try:
        with open(ficheiro, "r", encoding="utf-8") as f:
            resposta = json.load(f)

        dados = resposta.get("dados")

        if not isinstance(dados, dict):
            raise ValueError("Campo dados ausente ou inválido")

        id_votacao = dados.get("id")

        if not id_votacao:
            raise ValueError("ID da votação ausente")

        if str(id_votacao) != ficheiro.stem:
            raise ValueError("ID diferente do nome do ficheiro")

        if id_votacao in ids_encontrados:
            raise ValueError("ID duplicado")

        ids_encontrados.add(id_votacao)
        total_validos += 1

    except Exception as erro:
        total_invalidos += 1
        erros.append({
            "ficheiro": ficheiro.name,
            "erro": str(erro)
        })

print("\nVALIDAÇÃO DA EXTRAÇÃO")
print("=" * 45)
print("Ficheiros encontrados:", len(ficheiros))
print("Registos válidos:", total_validos)
print("Registos inválidos:", total_invalidos)
print("IDs distintos:", len(ids_encontrados))

if erros:
    print("\nERROS:")
    for erro in erros:
        print(erro)

if len(ficheiros) == 550 and total_validos == 550:
    print("\nVALIDAÇÃO CONCLUÍDA COM SUCESSO")
else:
    print("\nVALIDAÇÃO REQUER ATENÇÃO")

