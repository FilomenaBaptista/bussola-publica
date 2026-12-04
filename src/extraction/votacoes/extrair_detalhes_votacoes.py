
import csv
import json
import time
import requests

from pathlib import Path

# ==================================================
# CONFIGURAÇÕES
# ==================================================

FICHEIRO_IDS = Path(
    "data/processed/ids_votacoes_2025.csv"
)

PASTA_DESTINO = Path(
    "data/raw/votacoes/detalhes"
)

URL_BASE = (
    "https://dadosabertos.camara.leg.br/api/v2/votacoes"
)

INTERVALO = 0.3
MAX_TENTATIVAS = 3

HEADERS = {
    "Accept": "application/json"
}

# ==================================================
# PREPARAÇÃO
# ==================================================

if not FICHEIRO_IDS.exists():
    raise FileNotFoundError(
        f"Ficheiro não encontrado: {FICHEIRO_IDS}"
    )

PASTA_DESTINO.mkdir(
    parents=True,
    exist_ok=True
)

ficheiros = []
falhas = []

total_extraidos = 0
total_ignorados = 0

# ==================================================
# EXTRACÇÃO
# ==================================================

with open(
    FICHEIRO_IDS,
    "r",
    encoding="utf-8-sig",
    newline=""
) as ficheiro:

    leitor = csv.DictReader(ficheiro)

    with requests.Session() as sessao:

        sessao.headers.update(HEADERS)

        for linha in leitor:

            id_votacao = linha["id_votacao"]

            destino = PASTA_DESTINO / f"{id_votacao}.json"

            # Evitar repetir extrações concluídas
            if destino.exists():
                total_ignorados += 1
                continue

            url = f"{URL_BASE}/{id_votacao}"

            sucesso = False

            for tentativa in range(1, MAX_TENTATIVAS + 1):

                try:
                    resposta = sessao.get(
                        url,
                        timeout=30
                    )

                    resposta.raise_for_status()

                    dados = resposta.json()

                    if not isinstance(dados.get("dados"), dict):
                        raise ValueError(
                            "Resposta sem objeto 'dados' válido"
                        )

                    with open(
                        destino,
                        "w",
                        encoding="utf-8"
                    ) as saida:

                        json.dump(
                            dados,
                            saida,
                            ensure_ascii=False,
                            indent=2
                        )

                    total_extraidos += 1
                    sucesso = True

                    break

                except (
                    requests.RequestException,
                    ValueError
                ) as erro:

                    if tentativa < MAX_TENTATIVAS:
                        time.sleep(2 * tentativa)

                    else:
                        falhas.append({
                            "id_votacao": id_votacao,
                            "erro": str(erro)
                        })

            if sucesso:
                print(
                    f"Extraído: {id_votacao}"
                )

            time.sleep(INTERVALO)

# ==================================================
# REGISTO DAS FALHAS
# ==================================================

FICHEIRO_FALHAS = (
    PASTA_DESTINO / "falhas_extracao.json"
)

with open(
    FICHEIRO_FALHAS,
    "w",
    encoding="utf-8"
) as ficheiro:

    json.dump(
        falhas,
        ficheiro,
        ensure_ascii=False,
        indent=2
    )

# ==================================================
# RESULTADO
# ==================================================

print("\nEXTRACÇÃO CONCLUÍDA")
print("=" * 45)
print("Extraídos:", total_extraidos)
print("Ignorados:", total_ignorados)
print("Falhas:", len(falhas))
print("Destino:", PASTA_DESTINO)
