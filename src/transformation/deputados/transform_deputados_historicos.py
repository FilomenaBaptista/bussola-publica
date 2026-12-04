
import json
import pandas as pd
from pathlib import Path

# =====================================================
# CONFIGURAÇÕES
# =====================================================

PASTA_RAW = Path("data/raw/deputados/investigacao_votacoes")

ARQUIVO_SAIDA = Path("data/processed/deputados_historicos.csv")

# =====================================================
# VERIFICAR FICHEIROS
# =====================================================

ficheiros = list(PASTA_RAW.glob("*.json"))

ficheiros = [
    ficheiro for ficheiro in ficheiros
    if ficheiro.name != "falhas_extracao.json"
]

if len(ficheiros) != 52:
    raise ValueError(
        f"Esperados 52 perfis, encontrados {len(ficheiros)}."
    )

if ARQUIVO_SAIDA.exists():
    raise FileExistsError(
        f"{ARQUIVO_SAIDA} já existe. "
        "Não será sobrescrito."
    )

# =====================================================
# TRANSFORMAÇÃO
# =====================================================

registos = []

for caminho in ficheiros:

    with open(caminho, "r", encoding="utf-8") as ficheiro:
        conteudo = json.load(ficheiro)

    dados = conteudo.get("dados", {})
    status = dados.get("ultimoStatus") or {}

    registo = {
        "id": dados.get("id"),
        "nome": status.get("nome"),
        "sigla_partido": status.get("siglaPartido"),
        "sigla_uf": status.get("siglaUf"),
        "id_legislatura": status.get("idLegislatura"),
        "email": status.get("email"),
        "url_foto": status.get("urlFoto"),
        "municipio_nascimento": dados.get("municipioNascimento"),
        "uf_nascimento": dados.get("ufNascimento"),
        "escolaridade": dados.get("escolaridade"),
        "condicao_eleitoral": status.get("condicaoEleitoral"),
        "situacao_parlamentar": status.get("situacao")
    }

    registos.append(registo)

# =====================================================
# DATAFRAME
# =====================================================

df = pd.DataFrame(registos)

# Converter identificadores
df["id"] = pd.to_numeric(df["id"], errors="coerce").astype("Int64")

df["id_legislatura"] = pd.to_numeric(
    df["id_legislatura"],
    errors="coerce"
).astype("Int64")

# =====================================================
# VERIFICAR CAMPOS OBRIGATÓRIOS
# =====================================================

campos_obrigatorios = [
    "id",
    "nome",
    "sigla_partido",
    "sigla_uf",
    "id_legislatura"
]

for campo in campos_obrigatorios:
    df[campo] = df[campo].replace("", pd.NA)

registos_incompletos = df[
    df[campos_obrigatorios].isna().any(axis=1)
]

# Não exportar registos incompletos para o futuro LOAD.
df_validado = df.drop(registos_incompletos.index).copy()

# =====================================================
# VALIDAR IDENTIFICADORES
# =====================================================

duplicados = df_validado["id"].duplicated().sum()

# =====================================================
# EXPORTAR
# =====================================================

ARQUIVO_SAIDA.parent.mkdir(
    parents=True,
    exist_ok=True
)

df_validado.to_csv(
    ARQUIVO_SAIDA,
    index=False,
    encoding="utf-8-sig"
)

# Guardar separadamente os registos incompletos, se existirem.
if not registos_incompletos.empty:
    arquivo_incompletos = Path(
        "data/processed/deputados_historicos_incompletos.csv"
    )

    registos_incompletos.to_csv(
        arquivo_incompletos,
        index=False,
        encoding="utf-8-sig"
    )

# =====================================================
# RESUMO
# =====================================================

print("\nTRANSFORMAÇÃO DOS DEPUTADOS HISTÓRICOS")
print("=" * 55)

print("Perfis analisados:", len(ficheiros))
print("Registos preparados:", len(df_validado))
print("Registos incompletos:", len(registos_incompletos))
print("IDs duplicados:", duplicados)
print("Deputados distintos:", df_validado["id"].nunique())

print("\nCampos obrigatórios em falta:")

for campo in campos_obrigatorios:
    print(f"{campo}: {df[campo].isna().sum()}")

print("\nFicheiro gerado:")
print(ARQUIVO_SAIDA)
