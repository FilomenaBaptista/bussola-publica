print("SCRIPT INICIADO!")
import requests
import json
from pathlib import Path

# Endpoint da API
URL = "https://dadosabertos.camara.leg.br/api/v2/deputados"

# Configuração
ITENS_POR_PAGINA = 100

# Diretório de armazenamento
PASTA_RAW = Path("data/raw/deputados")

PASTA_RAW.mkdir(parents=True, exist_ok=True)

# Inicializar paginação
pagina = 1
total_deputados = 0

while True:

    parametros = {
        "pagina": pagina,
        "itens": ITENS_POR_PAGINA
    }

    try:

        resposta = requests.get(
            URL,
            params=parametros,
            timeout=30
        )

        resposta.raise_for_status()

        dados = resposta.json()

        deputados = dados["dados"]

        if not deputados:
            break

        # Guardar resposta original
        ficheiro = PASTA_RAW / f"deputados_pagina_{pagina}.json"

        with open(ficheiro, "w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

        total_deputados += len(deputados)

        print(f"Página {pagina}: {len(deputados)} deputados extraídos")

        pagina += 1

    except requests.exceptions.RequestException as erro:

        print(f"Erro na requisição: {erro}")
        break

    except (ValueError, KeyError) as erro:

        print(f"Erro no processamento da resposta: {erro}")
        break

print(f"Total de deputados extraídos: {total_deputados}")