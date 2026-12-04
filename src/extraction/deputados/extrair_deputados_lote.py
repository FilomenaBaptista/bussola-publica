
import requests
import json
import time
from pathlib import Path

# Caminhos
ficheiro_raw = Path("data/raw/consolidado/deputados.json")

pasta_destino = Path("data/raw/deputados_individuais")
pasta_destino.mkdir(parents=True, exist_ok=True)

# Ler dataset consolidado
with ficheiro_raw.open("r", encoding="utf-8") as f:
    dados = json.load(f)

deputados = dados["dados"]

# Agora vamos processar todos os deputados
lote = deputados

# Contadores
sucesso = 0
falhas = 0
ignorados = 0

# Lista para registar falhas
lista_falhas = []

# Configuração das tentativas
MAX_TENTATIVAS = 3
TEMPO_ESPERA = 2

headers = {
    "Accept": "application/json"
}

print("EXTRAÇÃO DE DEPUTADOS — BATCH")
print("=" * 50)
print("Total de deputados:", len(lote))

for indice, deputado in enumerate(lote, start=1):

    id_deputado = deputado["uri"].split("/")[-1]

    ficheiro = pasta_destino / f"{id_deputado}.json"

    # Verificar se já foi extraído
    if ficheiro.exists():

        ignorados += 1

    else:

        url = (
            f"https://dadosabertos.camara.leg.br/api/v2/"
            f"deputados/{id_deputado}"
        )

        tentativa = 1
        extraido = False

        while tentativa <= MAX_TENTATIVAS:

            try:

                response = requests.get(
                    url,
                    headers=headers,
                    timeout=30
                )

                if response.status_code == 200:

                    dados_individuais = response.json()

                    with ficheiro.open("w", encoding="utf-8") as f:

                        json.dump(
                            dados_individuais,
                            f,
                            ensure_ascii=False,
                            indent=4
                        )

                    sucesso += 1
                    extraido = True

                    break

                else:

                    print(
                        f"Deputado {id_deputado} | "
                        f"Tentativa {tentativa} | "
                        f"Status HTTP: {response.status_code}"
                    )

            except requests.exceptions.RequestException as erro:

                print(
                    f"Deputado {id_deputado} | "
                    f"Tentativa {tentativa} | "
                    f"Erro: {erro}"
                )

            if tentativa < MAX_TENTATIVAS:

                time.sleep(TEMPO_ESPERA)

            tentativa += 1

        if not extraido:

            falhas += 1

            lista_falhas.append({
                "id": id_deputado,
                "tentativas": MAX_TENTATIVAS,
                "erro": "Falha após todas as tentativas"
            })

        # Pausa entre deputados
        time.sleep(1)

    # Mostrar progresso a cada 25 deputados
    if indice % 25 == 0:

        print(
            f"Progresso: {indice}/{len(lote)} | "
            f"Extraídos: {sucesso} | "
            f"Ignorados: {ignorados} | "
            f"Falhas: {falhas}"
        )

# Guardar relatório de falhas
ficheiro_falhas = pasta_destino / "falhas_extracao.json"

with ficheiro_falhas.open("w", encoding="utf-8") as f:

    json.dump(
        lista_falhas,
        f,
        ensure_ascii=False,
        indent=4
    )

# Resumo
print("\nEXTRAÇÃO CONCLUÍDA")
print("=" * 50)

print("Total processado:", len(lote))
print("Extraídos nesta execução:", sucesso)
print("Já existentes/ignorados:", ignorados)
print("Falhas:", falhas)

print("Relatório de falhas:", ficheiro_falhas)
