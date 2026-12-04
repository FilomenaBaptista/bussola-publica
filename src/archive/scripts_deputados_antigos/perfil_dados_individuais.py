import json
import csv
from pathlib import Path
from collections import defaultdict, Counter

# ==================================================
# CAMINHOS
# ==================================================

pasta_raw = Path("data/raw/deputados_individuais")

pasta_relatorios = Path("reports/profiling")
pasta_relatorios.mkdir(
    parents=True,
    exist_ok=True
)

# ==================================================
# FUNÇÕES AUXILIARES
# ==================================================

def identificar_tipo(valor):

    if valor is None:
        return "null"

    elif isinstance(valor, bool):
        return "boolean"

    elif isinstance(valor, int):
        return "integer"

    elif isinstance(valor, float):
        return "float"

    elif isinstance(valor, str):
        return "string"

    elif isinstance(valor, list):
        return "list"

    elif isinstance(valor, dict):
        return "object"

    else:
        return type(valor).__name__


def valor_vazio(valor):

    if valor is None:
        return True

    if isinstance(valor, str):
        return valor.strip() == ""

    if isinstance(valor, list):
        return len(valor) == 0

    if isinstance(valor, dict):
        return len(valor) == 0

    return False


# ==================================================
# ESTRUTURAS PARA PERFILAGEM
# ==================================================

perfil_campos = defaultdict(
    lambda: {
        "presente": 0,
        "nulo": 0,
        "vazio": 0,
        "tipos": Counter()
    }
)

total_deputados = 0
ficheiros_invalidos = []

# ==================================================
# FUNÇÃO PARA ANALISAR CAMPOS
# ==================================================

def analisar_objeto(objeto, prefixo=""):

    for campo, valor in objeto.items():

        if prefixo:
            nome_campo = f"{prefixo}.{campo}"
        else:
            nome_campo = campo

        # Presença do campo
        perfil_campos[nome_campo]["presente"] += 1

        # Tipo de dado
        tipo = identificar_tipo(valor)

        perfil_campos[nome_campo]["tipos"][tipo] += 1

        # Valores nulos
        if valor is None:

            perfil_campos[nome_campo]["nulo"] += 1

        # Valores vazios
        if valor_vazio(valor):

            perfil_campos[nome_campo]["vazio"] += 1

        # Analisar objectos aninhados
        if isinstance(valor, dict):

            analisar_objeto(
                valor,
                nome_campo
            )


# ==================================================
# PERCORRER OS FICHEIROS
# ==================================================

print("DATA PROFILING — DEPUTADOS INDIVIDUAIS")
print("=" * 60)

ficheiros = list(
    pasta_raw.glob("*.json")
)

# Excluir ficheiros de relatórios
ficheiros = [
    ficheiro
    for ficheiro in ficheiros
    if ficheiro.name not in [
        "falhas_extracao.json",
        "relatorio_validacao.json"
    ]
]

print("Ficheiros encontrados:", len(ficheiros))

for ficheiro in ficheiros:

    try:

        with ficheiro.open(
            "r",
            encoding="utf-8"
        ) as f:

            dados_json = json.load(f)

        dados_deputado = dados_json.get("dados")

        if isinstance(dados_deputado, dict):

            total_deputados += 1

            analisar_objeto(
                dados_deputado
            )

        else:

            ficheiros_invalidos.append(
                ficheiro.name
            )

    except Exception as erro:

        ficheiros_invalidos.append({
            "ficheiro": ficheiro.name,
            "erro": str(erro)
        })


# ==================================================
# CONSTRUIR RELATÓRIO
# ==================================================

relatorio_campos = []

for campo, estatisticas in perfil_campos.items():

    presente = estatisticas["presente"]

    percentagem_presenca = (
        presente / total_deputados * 100
        if total_deputados > 0
        else 0
    )

    tipos = estatisticas["tipos"]

    tipos_formatados = ", ".join(
        f"{tipo}: {quantidade}"
        for tipo, quantidade in tipos.items()
    )

    relatorio_campos.append({

        "campo": campo,

        "presente": presente,

        "ausente": (
            total_deputados - presente
        ),

        "percentagem_presenca": round(
            percentagem_presenca,
            2
        ),

        "nulo": estatisticas["nulo"],

        "vazio": estatisticas["vazio"],

        "tipos": tipos_formatados

    })


# Ordenar campos por nome
relatorio_campos.sort(
    key=lambda item: item["campo"]
)


# ==================================================
# GUARDAR CSV
# ==================================================

ficheiro_csv = (
    pasta_relatorios
    / "profiling_deputados_individuais.csv"
)

with ficheiro_csv.open(
    "w",
    encoding="utf-8-sig",
    newline=""
) as f:

    campos_csv = [
        "campo",
        "presente",
        "ausente",
        "percentagem_presenca",
        "nulo",
        "vazio",
        "tipos"
    ]

    escritor = csv.DictWriter(
        f,
        fieldnames=campos_csv
    )

    escritor.writeheader()

    escritor.writerows(
        relatorio_campos
    )


# ==================================================
# GUARDAR JSON
# ==================================================

relatorio_json = {

    "total_ficheiros": len(ficheiros),

    "total_deputados_analisados": (
        total_deputados
    ),

    "total_campos_identificados": (
        len(relatorio_campos)
    ),

    "ficheiros_invalidos": (
        ficheiros_invalidos
    ),

    "campos": relatorio_campos

}

ficheiro_json = (
    pasta_relatorios
    / "profiling_deputados_individuais.json"
)

with ficheiro_json.open(
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        relatorio_json,
        f,
        ensure_ascii=False,
        indent=4
    )


# ==================================================
# RESULTADO
# ==================================================

print("\nRESULTADO DO PROFILING")
print("=" * 60)

print(
    "Deputados analisados:",
    total_deputados
)

print(
    "Campos identificados:",
    len(relatorio_campos)
)

print(
    "Ficheiros inválidos:",
    len(ficheiros_invalidos)
)

print("\nRelatórios gerados:")

print(ficheiro_csv)
print(ficheiro_json)