
import csv
import ijson
from pathlib import Path

# ==================================================
# CONFIGURAÇÕES
# ==================================================

FICHEIRO_ORIGEM = Path(
    "data/raw/votacoes/votacoesVotos_2025.json"
)

FICHEIRO_DESTINO = Path(
    "data/processed/votos_deputados_2025.csv"
)

# ==================================================
# PREPARAÇÃO
# ==================================================

FICHEIRO_DESTINO.parent.mkdir(
    parents=True,
    exist_ok=True
)

if not FICHEIRO_ORIGEM.exists():
    raise FileNotFoundError(
        f"Ficheiro de origem não encontrado: {FICHEIRO_ORIGEM}"
    )

if FICHEIRO_DESTINO.exists():
    raise FileExistsError(
        f"O ficheiro de destino já existe: {FICHEIRO_DESTINO}. "
        "Não será substituído."
    )

COLUNAS = [
    "id_votacao",
    "uri_votacao",
    "data_hora_voto",
    "id_deputado",
    "nome_deputado",
    "partido_no_momento",
    "uf_no_momento",
    "id_legislatura",
    "voto_original"
]

# ==================================================
# TRANSFORMAÇÃO
# ==================================================

total_registos = 0

with open(
    FICHEIRO_ORIGEM,
    "rb"
) as ficheiro_entrada:

    registos = ijson.items(
        ficheiro_entrada,
        "dados.item"
    )

    with open(
        FICHEIRO_DESTINO,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as ficheiro_saida:

        escritor = csv.DictWriter(
            ficheiro_saida,
            fieldnames=COLUNAS
        )

        escritor.writeheader()

        for registo in registos:

            deputado = registo.get("deputado_") or {}

            linha = {
                "id_votacao": registo.get("idVotacao"),
                "uri_votacao": registo.get("uriVotacao"),
                "data_hora_voto": registo.get("dataHoraVoto"),
                "id_deputado": deputado.get("id"),
                "nome_deputado": deputado.get("nome"),
                "partido_no_momento": deputado.get("siglaPartido"),
                "uf_no_momento": deputado.get("siglaUf"),
                "id_legislatura": deputado.get("idLegislatura"),
                "voto_original": registo.get("voto")
            }

            escritor.writerow(linha)

            total_registos += 1

            if total_registos % 25000 == 0:
                print(
                    f"Registos transformados: {total_registos}"
                )

# ==================================================
# RESULTADO
# ==================================================

print("\nTRANSFORMAÇÃO CONCLUÍDA")
print("=" * 45)
print("Total de registos:", total_registos)
print("Ficheiro gerado:", FICHEIRO_DESTINO)
