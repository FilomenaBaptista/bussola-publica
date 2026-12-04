import json
from pathlib import Path

# Caminhos
ficheiro_consolidado = Path(
    "data/raw/consolidado/deputados.json"
)

pasta_individuais = Path(
    "data/raw/deputados_individuais"
)

# Ler lista original dos deputados
with ficheiro_consolidado.open(
    "r",
    encoding="utf-8"
) as f:

    dados = json.load(f)

deputados = dados["dados"]

# IDs esperados
ids_esperados = {
    deputado["uri"].split("/")[-1]
    for deputado in deputados
}

# Contadores
existentes = 0
validos = 0
invalidos = 0
faltantes = []

# Relatórios
lista_invalidos = []
lista_validos = []

print("VALIDAÇÃO DOS DADOS INDIVIDUAIS")
print("=" * 50)

print("IDs esperados:", len(ids_esperados))

# Percorrer todos os IDs esperados
for id_deputado in ids_esperados:

    ficheiro = (
        pasta_individuais
        / f"{id_deputado}.json"
    )

    # Verificar existência
    if not ficheiro.exists():

        faltantes.append(id_deputado)
        continue

    existentes += 1

    try:

        # Ler JSON
        with ficheiro.open(
            "r",
            encoding="utf-8"
        ) as f:

            dados_individuais = json.load(f)

        # Verificar estrutura
        if "dados" not in dados_individuais:

            invalidos += 1

            lista_invalidos.append({
                "id": id_deputado,
                "motivo": "Campo 'dados' inexistente"
            })

            continue

        dados_deputado = dados_individuais["dados"]

        # Verificar se dados é um objeto
        if not isinstance(dados_deputado, dict):

            invalidos += 1

            lista_invalidos.append({
                "id": id_deputado,
                "motivo": "Campo 'dados' não é um objeto"
            })

            continue

        # Verificar ID interno
        id_interno = str(
            dados_deputado.get("id")
        )

        if id_interno != id_deputado:

            invalidos += 1

            lista_invalidos.append({
                "id": id_deputado,
                "motivo": (
                    f"ID interno diferente: "
                    f"{id_interno}"
                )
            })

            continue

        # Se chegou aqui, o ficheiro é válido
        validos += 1

        lista_validos.append(id_deputado)

    except json.JSONDecodeError:

        invalidos += 1

        lista_invalidos.append({
            "id": id_deputado,
            "motivo": "JSON inválido"
        })

    except Exception as erro:

        invalidos += 1

        lista_invalidos.append({
            "id": id_deputado,
            "motivo": str(erro)
        })


# Resumo da validação
print("\nRESULTADO DA VALIDAÇÃO")
print("=" * 50)

print("Esperados:", len(ids_esperados))
print("Existentes:", existentes)
print("Válidos:", validos)
print("Inválidos:", invalidos)
print("Em falta:", len(faltantes))


# Percentagem de validade
if len(ids_esperados) > 0:

    percentagem = (
        validos / len(ids_esperados)
    ) * 100

    print(
        f"Percentagem válida: "
        f"{percentagem:.2f}%"
    )


# Mostrar ficheiros em falta
if faltantes:

    print("\nFICHEIROS EM FALTA:")

    for id_deputado in faltantes:

        print(id_deputado)


# Mostrar ficheiros inválidos
if lista_invalidos:

    print("\nFICHEIROS INVÁLIDOS:")

    for item in lista_invalidos:

        print(
            f"ID: {item['id']} | "
            f"Motivo: {item['motivo']}"
        )


# Guardar relatório
relatorio = {
    "total_esperados": len(ids_esperados),
    "existentes": existentes,
    "validos": validos,
    "invalidos": invalidos,
    "faltantes": faltantes,
    "lista_invalidos": lista_invalidos
}

ficheiro_relatorio = (
    pasta_individuais
    / "relatorio_validacao.json"
)

with ficheiro_relatorio.open(
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        relatorio,
        f,
        ensure_ascii=False,
        indent=4
    )


print("\nRelatório guardado em:")
print(ficheiro_relatorio)