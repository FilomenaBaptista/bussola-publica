
import json
import time
from pathlib import Path

import requests

# ==================================================
# CONFIGURAÇÕES
# ==================================================

URL_BASE = "https://dadosabertos.camara.leg.br/api/v2/deputados"

PASTA_DESTINO = Path(
    "data/raw/deputados/historicos_votacoes"
)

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

PASTA_DESTINO.mkdir(parents=True, exist_ok=True)

if any(PASTA_DESTINO.iterdir()):
    raise FileExistsError(
        f"A pasta {PASTA_DESTINO} já contém ficheiros. "
        "Não vou sobrescrever os dados."
    )

sucessos = 0
falhas = []

# ==================================================
# EXTRACÇÃO
# ==================================================

for deputado_id in IDS_DEPUTADOS:

    url = f"{URL_BASE}/{deputado_id}/historico"

    try:
        resposta = requests.get(
            url,
            headers={"Accept": "application/json"},
            timeout=30
        )

        resposta.raise_for_status()

        dados = resposta.json()

        if not isinstance(dados.get("dados"), list):
            raise ValueError("Estrutura de histórico inesperada")

        caminho = (
            PASTA_DESTINO /
            f"{deputado_id}_historico.json"
        )

        with open(caminho, "w", encoding="utf-8") as ficheiro:
            json.dump(
                dados,
                ficheiro,
                ensure_ascii=False,
                indent=4
            )

        sucessos += 1

        print(f"Histórico {deputado_id}: extraído")

    except (requests.RequestException, ValueError) as erro:

        falhas.append({
            "id_deputado": deputado_id,
            "erro": str(erro)
        })

        print(f"Histórico {deputado_id}: falha - {erro}")

    time.sleep(0.2)

# ==================================================
# RESUMO
# ==================================================

print("\nEXTRACÇÃO DOS HISTÓRICOS CONCLUÍDA")
print("=" * 50)

print("Deputados:", len(IDS_DEPUTADOS))
print("Históricos extraídos:", sucessos)
print("Falhas:", len(falhas))

if falhas:

    caminho_falhas = PASTA_DESTINO / "falhas_extracao.json"

    with open(caminho_falhas, "w", encoding="utf-8") as ficheiro:
        json.dump(
            falhas,
            ficheiro,
            ensure_ascii=False,
            indent=4
        )

    print("Falhas guardadas em:", caminho_falhas)
