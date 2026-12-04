import json
import pandas as pd
from pathlib import Path


# ==========================================
# 1. DEFINIR DIRETÓRIOS
# ==========================================

diretorio = Path("data/raw/deputados_individuais")

diretorio_saida = Path("data/processed")

ficheiro_saida = diretorio_saida / "deputados_enriquecido.csv"


# ==========================================
# 2. LISTA PARA ARMAZENAR OS DADOS
# ==========================================

dados_enriquecidos = []


# ==========================================
# 3. PERCORRER OS FICHEIROS JSON
# ==========================================

for ficheiro in diretorio.glob("*.json"):

    # Ignorar ficheiros que não sejam de deputados
    # Exemplo: falhas_extracao.json
    if not ficheiro.stem.isdigit():
        continue

    # Abrir o ficheiro JSON
    with open(ficheiro, "r", encoding="utf-8") as arquivo:
        dados_json = json.load(arquivo)

    # Garantir que o conteúdo é um dicionário
    if not isinstance(dados_json, dict):
        continue


    # ==========================================
    # 4. ACEDER À ESTRUTURA INTERNA DA API
    # ==========================================

    # Os dados do deputado estão dentro da chave "dados"
    deputado_api = dados_json.get("dados", dados_json)

    # Garantir que deputado_api é um dicionário
    if not isinstance(deputado_api, dict):
        continue


    # ==========================================
    # 5. EXTRAIR O ÚLTIMO STATUS
    # ==========================================

    ultimo_status = deputado_api.get("ultimoStatus", {})

    # Garantir que ultimoStatus é um dicionário
    if not isinstance(ultimo_status, dict):
        ultimo_status = {}


    # ==========================================
    # 6. SELECIONAR OS CAMPOS RELEVANTES
    # ==========================================

    deputado = {
        "id": deputado_api.get("id"),
        "municipio_nascimento": deputado_api.get("municipioNascimento"),
        "uf_nascimento": deputado_api.get("ufNascimento"),
        "escolaridade": deputado_api.get("escolaridade"),
        "condicao_eleitoral": ultimo_status.get("condicaoEleitoral"),
        "situacao_parlamentar": ultimo_status.get("situacao")
    }


    # Adicionar à lista
    dados_enriquecidos.append(deputado)


# ==========================================
# 7. CRIAR DATAFRAME
# ==========================================

df = pd.DataFrame(dados_enriquecidos)


# ==========================================
# 8. ORDENAR PELO ID
# ==========================================

if not df.empty:
    df = df.sort_values("id")


# ==========================================
# 9. CRIAR DIRETÓRIO DE SAÍDA
# ==========================================

diretorio_saida.mkdir(parents=True, exist_ok=True)


# ==========================================
# 10. EXPORTAR CSV
# ==========================================

df.to_csv(
    ficheiro_saida,
    index=False,
    encoding="utf-8"
)


# ==========================================
# 11. RESULTADO DA EXECUÇÃO
# ==========================================

print("ENRIQUECIMENTO CONCLUÍDO")
print("=" * 40)

print("Total de deputados:", len(df))
print("Total de colunas:", len(df.columns))

print("\nCOLUNAS:")
print(list(df.columns))

print("\nVALORES NULOS POR COLUNA:")
print(df.isnull().sum())

print("\nPRIMEIRAS 5 LINHAS:")
print(df.head())

print("\nFicheiro criado:")
print(ficheiro_saida)