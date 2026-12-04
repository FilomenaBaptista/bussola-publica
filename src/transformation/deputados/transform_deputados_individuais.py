import json
import pandas as pd
from pathlib import Path

# ==================================================
# CAMINHOS
# ==================================================

pasta_raw = Path("data/raw/deputados_individuais")
pasta_processed = Path("data/processed")

pasta_processed.mkdir(parents=True, exist_ok=True)

ficheiro_saida = pasta_processed / "deputados_transformados.csv"
ficheiro_erros = pasta_processed / "erros_transformacao.json"


# ==================================================
# INICIALIZAÇÃO
# ==================================================

registos = []
erros = []

ficheiros = [
    ficheiro
    for ficheiro in pasta_raw.glob("*.json")
    if ficheiro.stem.isdigit()
]

print("TRANSFORMAÇÃO DE DEPUTADOS")
print("=" * 50)
print("Ficheiros encontrados:", len(ficheiros))


# ==================================================
# TRANSFORMAÇÃO
# ==================================================

for indice, ficheiro in enumerate(ficheiros, start=1):

    try:

        # Ler JSON
        with ficheiro.open("r", encoding="utf-8") as f:
            json_deputado = json.load(f)

        # Aceder aos dados principais
        dados = json_deputado["dados"]

        # Aceder ao último status parlamentar
        status = dados["ultimoStatus"]

        # Extrair os campos pretendidos
        deputado = {
            "id": dados.get("id"),
            "nome": status.get("nome"),
            "partido": status.get("siglaPartido"),
            "uf": status.get("siglaUf"),
            "legislatura": status.get("idLegislatura"),
            "email": status.get("email"),
            "url_foto": status.get("urlFoto"),
            "municipio_nascimento": dados.get("municipioNascimento"),
            "uf_nascimento": dados.get("ufNascimento"),
            "escolaridade": dados.get("escolaridade"),
            "condicao_eleitoral": status.get("condicaoEleitoral"),
            "situacao_parlamentar": status.get("situacao"),
        }

        # Adicionar o deputado à lista
        registos.append(deputado)

    except Exception as erro:

        # Registar ficheiros que não conseguiram ser transformados
        erros.append({
            "ficheiro": ficheiro.name,
            "erro": str(erro)
        })

    # Mostrar progresso a cada 100 ficheiros
    if indice % 100 == 0:

        print(f"Progresso: {indice}/{len(ficheiros)}")


# ==================================================
# CRIAR DATAFRAME
# ==================================================

df = pd.DataFrame(registos)


# ==================================================
# EXPORTAR DATASET
# ==================================================

df.to_csv(
    ficheiro_saida,
    index=False,
    encoding="utf-8-sig"
)


# ==================================================
# EXPORTAR ERROS
# ==================================================

with ficheiro_erros.open("w", encoding="utf-8") as f:

    json.dump(
        erros,
        f,
        ensure_ascii=False,
        indent=4
    )


# ==================================================
# RESUMO
# ==================================================

print("\nTRANSFORMAÇÃO CONCLUÍDA")
print("=" * 50)

print("Total de ficheiros:", len(ficheiros))
print("Transformados com sucesso:", len(registos))
print("Erros:", len(erros))

print("Dataset criado:", ficheiro_saida)
print("Relatório de erros:", ficheiro_erros)

print("\nDimensão do dataset:", df.shape)

print("\nPrimeiras linhas:")
print(df.head())