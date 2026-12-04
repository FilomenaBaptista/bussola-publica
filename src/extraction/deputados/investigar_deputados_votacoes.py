
import json
import time
from pathlib import Path

import requests

# ==================================================
# CONFIGURAÇÕES
# ==================================================

URL_BASE = "https://dadosabertos.camara.leg.br/api/v2/deputados"

PASTA_RAW = Path("data/raw/deputados/investigacao_votacoes")

IDS_DEPUTADOS = [
    138286, 141470, 141480, 143942, 163321,
    204376, 204422, 204448, 204507, 204514,
    204573, 205865, 208297, 218086, 219585,
    220531, 220575, 220577, 220579, 220580,
    220600, 220619, 220639, 220659, 222429,
    223128, 225730, 226179, 226708, 227433,
    227660, 229432, 230762, 230764, 231911,
    233218, 233598, 234253, 234310, 234388,
    234406, 234673, 234788, 73531, 74065,
    74095, 74141, 74159, 74283, 74299,
    77003, 92346
]

# ==================================================
# PREPARAÇÃO
# ==================================================

PASTA_RAW.mkdir(parents=True, exist_ok=True)

if any(PASTA_RAW.iterdir()):
    raise FileExistsError(
        f"A pasta {PASTA_RAW} já contém ficheiros. "
        "Não vou sobrescrever os dados existentes."
    )

headers = {
    "Accept": "application/json"
}

sucessos = 0
falhas = []

# ==================================================
# EXTRACÇÃO
# ==================================================

for deputado_id in IDS_DEPUTADOS:

    url = f"{URL_BASE}/{deputado_id}"

    try:
        resposta = requests.get(
            url,
            headers=headers,
            timeout=30
        )

        resposta.raise_for_status()

        dados = resposta.json()

        if not dados.get("dados"):
            falhas.append({
                "id": deputado_id,
                "motivo": "Resposta sem campo dados"
            })
            continue

        caminho = PASTA_RAW / f"{deputado_id}.json"

        with open(caminho, "w", encoding="utf-8") as ficheiro:
            json.dump(
                dados,
                ficheiro,
                ensure_ascii=False,
                indent=4
            )

        sucessos += 1

        print(f"Deputado {deputado_id}: extraído")

    except (requests.RequestException, ValueError) as erro:
        falhas.append({
            "id": deputado_id,
            "motivo": str(erro)
        })

        print(f"Deputado {deputado_id}: erro - {erro}")

    time.sleep(0.2)

# ==================================================
# RESUMO
# ==================================================

print("\nINVESTIGAÇÃO DOS DEPUTADOS CONCLUÍDA")
print("=" * 50)

print("IDs recebidos:", len(IDS_DEPUTADOS))
print("Extraídos:", sucessos)
print("Falhas:", len(falhas))

if falhas:
    caminho_falhas = PASTA_RAW / "falhas_extracao.json"

    with open(caminho_falhas, "w", encoding="utf-8") as ficheiro:
        json.dump(
            falhas,
            ficheiro,
            ensure_ascii=False,
            indent=4
        )

    print("\nIDs com falhas:")
    for falha in falhas:
        print(falha)
