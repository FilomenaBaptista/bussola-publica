import ijson

CAMINHO_JSON = "data/raw/votacoes/votacoesVotos_2025.json"

with open(CAMINHO_JSON, "rb") as ficheiro:
    registos = ijson.items(ficheiro, "dados.item")

    for i, registo in enumerate(registos):
        print(f"\nREGISTO {i + 1}")
        print("=" * 50)

        print("\nCampos principais:")
        for campo in registo.keys():
            print(f"- {campo}")

        print("\nValores do registo:")
        for campo, valor in registo.items():
            if campo != "deputado_":
                print(f"{campo}: {valor}")

        print("\nCampos do deputado:")
        for campo, valor in registo["deputado_"].items():
            print(f"{campo}: {valor}")

        if i == 2:
            break