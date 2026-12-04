
import json
import pandas as pd
from pathlib import Path

# ==================================================
# CONFIGURAÇÕES
# ==================================================

PASTA_RAW = Path("data/raw/deputados/historicos_votacoes")

ARQUIVO_SAIDA = Path(
    "data/processed/historico_deputados.csv"
)

# ==================================================
# VERIFICAR FICHEIROS
# ==================================================

ficheiros = list(
    PASTA_RAW.glob("*_historico.json")
)

if not ficheiros:
    raise FileNotFoundError(
        f"Nenhum histórico encontrado em {PASTA_RAW}"
    )

if ARQUIVO_SAIDA.exists():
    raise FileExistsError(
        f"O ficheiro {ARQUIVO_SAIDA} já existe. "
        "Não será sobrescrito."
    )

# ==================================================
# TRANSFORMAÇÃO
# ==================================================

registos = []
total_eventos = 0

for caminho in ficheiros:

    with open(caminho, "r", encoding="utf-8") as ficheiro:
        conteudo = json.load(ficheiro)

    eventos = conteudo.get("dados", [])

    for evento in eventos:

        registo = {
            "id_deputado": evento.get("id"),
            "nome": evento.get("nome"),
            "nome_eleitoral": evento.get("nomeEleitoral"),
            "id_legislatura": evento.get("idLegislatura"),
            "data_hora": evento.get("dataHora"),
            "sigla_partido": evento.get("siglaPartido"),
            "uri_partido": evento.get("uriPartido"),
            "sigla_uf": evento.get("siglaUf"),
            "email": evento.get("email"),
            "url_foto": evento.get("urlFoto"),
            "situacao": evento.get("situacao"),
            "condicao_eleitoral": evento.get("condicaoEleitoral"),
            "descricao_status": evento.get("descricaoStatus")
        }

        registos.append(registo)
        total_eventos += 1

# ==================================================
# DATAFRAME
# ==================================================

df = pd.DataFrame(registos)

# Converter tipos de dados
df["id_deputado"] = pd.to_numeric(
    df["id_deputado"],
    errors="coerce"
).astype("Int64")

df["id_legislatura"] = pd.to_numeric(
    df["id_legislatura"],
    errors="coerce"
).astype("Int64")

df["data_hora"] = pd.to_datetime(
    df["data_hora"],
    errors="coerce"
)

# ==================================================
# EXPORTAÇÃO
# ==================================================

ARQUIVO_SAIDA.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    ARQUIVO_SAIDA,
    index=False,
    encoding="utf-8-sig"
)

# ==================================================
# RESUMO
# ==================================================

print("\nTRANSFORMAÇÃO DOS HISTÓRICOS CONCLUÍDA")
print("=" * 55)

print("Ficheiros analisados:", len(ficheiros))
print("Eventos históricos:", total_eventos)
print("Deputados distintos:", df["id_deputado"].nunique())
print("Colunas:", len(df.columns))

print("\nFicheiro gerado:")
print(ARQUIVO_SAIDA)
