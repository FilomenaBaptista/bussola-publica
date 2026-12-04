
import csv
import json
from pathlib import Path

# ==================================================
# CONFIGURAÇÕES
# ==================================================

PASTA_ORIGEM = Path(
    "data/raw/votacoes/detalhes"
)

PASTA_DESTINO = Path(
    "data/processed"
)

FICHEIRO_VOTACOES = (
    PASTA_DESTINO / "votacoes_transformadas.csv"
)

FICHEIRO_PROPOSICOES = (
    PASTA_DESTINO / "proposicoes_transformadas.csv"
)

FICHEIRO_RELACOES = (
    PASTA_DESTINO / "votacao_proposicao.csv"
)

COLUNAS_VOTACOES = [
    "id_votacao",
    "uri",
    "data",
    "data_hora_registro",
    "sigla_orgao",
    "id_orgao",
    "uri_orgao",
    "id_evento",
    "uri_evento",
    "descricao",
    "aprovacao",
    "descricao_abertura",
    "data_hora_abertura"
]

COLUNAS_PROPOSICOES = [
    "id_proposicao",
    "uri",
    "sigla_tipo",
    "codigo_tipo",
    "numero",
    "ano",
    "ementa",
    "data_apresentacao"
]

COLUNAS_RELACOES = [
    "id_votacao",
    "id_proposicao",
    "tipo_relacao"
]

# ==================================================
# PREPARAÇÃO
# ==================================================

if not PASTA_ORIGEM.exists():
    raise FileNotFoundError(
        f"Pasta de origem não encontrada: {PASTA_ORIGEM}"
    )

PASTA_DESTINO.mkdir(
    parents=True,
    exist_ok=True
)

ficheiros_saida = [
    FICHEIRO_VOTACOES,
    FICHEIRO_PROPOSICOES,
    FICHEIRO_RELACOES
]

for ficheiro in ficheiros_saida:
    if ficheiro.exists():
        raise FileExistsError(
            f"O ficheiro já existe: {ficheiro}. "
            "Não será substituído."
        )

ficheiros_json = sorted(
    ficheiro
    for ficheiro in PASTA_ORIGEM.glob("*.json")
    if ficheiro.name != "falhas_extracao.json"
)

# Dicionários para evitar duplicados
votacoes = {}
proposicoes = {}
relacoes = {}

# ==================================================
# TRANSFORMAÇÃO
# ==================================================

for ficheiro in ficheiros_json:

    with open(
        ficheiro,
        "r",
        encoding="utf-8"
    ) as entrada:

        resposta = json.load(entrada)

    dados = resposta.get("dados")

    if not isinstance(dados, dict):
        raise ValueError(
            f"Estrutura inválida no ficheiro: {ficheiro.name}"
        )

    id_votacao = dados.get("id")

    if not id_votacao:
        raise ValueError(
            f"ID da votação ausente: {ficheiro.name}"
        )

    if str(id_votacao) != ficheiro.stem:
        raise ValueError(
            f"ID diferente do nome do ficheiro: {ficheiro.name}"
        )

    # --------------------------------------------------
    # 1. VOTAÇÕES
    # --------------------------------------------------

    votacoes[id_votacao] = {
        "id_votacao": id_votacao,
        "uri": dados.get("uri"),
        "data": dados.get("data"),
        "data_hora_registro": dados.get("dataHoraRegistro"),
        "sigla_orgao": dados.get("siglaOrgao"),
        "id_orgao": dados.get("idOrgao"),
        "uri_orgao": dados.get("uriOrgao"),
        "id_evento": dados.get("idEvento"),
        "uri_evento": dados.get("uriEvento"),
        "descricao": dados.get("descricao"),
        "aprovacao": dados.get("aprovacao"),
        "descricao_abertura": dados.get(
            "descUltimaAberturaVotacao"
        ),
        "data_hora_abertura": dados.get(
            "dataHoraUltimaAberturaVotacao"
        )
    }

    # --------------------------------------------------
    # 2. PROPOSIÇÕES AFECTADAS
    # 3. OBJECTOS POSSÍVEIS
    # --------------------------------------------------

    listas_relacionadas = [
        (
            "proposicoesAfetadas",
            "AFETADA"
        ),
        (
            "objetosPossiveis",
            "OBJETO_POSSIVEL"
        )
    ]

    for nome_lista, tipo_relacao in listas_relacionadas:

        lista = dados.get(nome_lista) or []

        if not isinstance(lista, list):
            raise ValueError(
                f"Lista inválida '{nome_lista}' "
                f"na votação {id_votacao}"
            )

        for proposicao in lista:

            id_proposicao = proposicao.get("id")

            if id_proposicao is None:
                continue

            # Evitar duplicação de proposições
            if id_proposicao not in proposicoes:

                proposicoes[id_proposicao] = {
                    "id_proposicao": id_proposicao,
                    "uri": proposicao.get("uri"),
                    "sigla_tipo": proposicao.get("siglaTipo"),
                    "codigo_tipo": proposicao.get("codTipo"),
                    "numero": proposicao.get("numero"),
                    "ano": proposicao.get("ano"),
                    "ementa": proposicao.get("ementa"),
                    "data_apresentacao": proposicao.get(
                        "dataApresentacao"
                    )
                }

            # Evitar duplicação da mesma relação
            chave_relacao = (
                id_votacao,
                id_proposicao,
                tipo_relacao
            )

            relacoes[chave_relacao] = {
                "id_votacao": id_votacao,
                "id_proposicao": id_proposicao,
                "tipo_relacao": tipo_relacao
            }

# ==================================================
# EXPORTAÇÃO CSV
# ==================================================

def exportar_csv(caminho, colunas, registos):

    with open(
        caminho,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as saida:

        escritor = csv.DictWriter(
            saida,
            fieldnames=colunas
        )

        escritor.writeheader()
        escritor.writerows(registos.values())


exportar_csv(
    FICHEIRO_VOTACOES,
    COLUNAS_VOTACOES,
    votacoes
)

exportar_csv(
    FICHEIRO_PROPOSICOES,
    COLUNAS_PROPOSICOES,
    proposicoes
)

exportar_csv(
    FICHEIRO_RELACOES,
    COLUNAS_RELACOES,
    relacoes
)

# ==================================================
# RESULTADO
# ==================================================

print("\nTRANSFORMAÇÃO DOS METADADOS CONCLUÍDA")
print("=" * 50)

print("Ficheiros JSON analisados:", len(ficheiros_json))
print("Votações transformadas:", len(votacoes))
print("Proposições distintas:", len(proposicoes))
print("Relações votação-proposição:", len(relacoes))

print("\nFicheiros gerados:")
print(FICHEIRO_VOTACOES)
print(FICHEIRO_PROPOSICOES)
print(FICHEIRO_RELACOES)
