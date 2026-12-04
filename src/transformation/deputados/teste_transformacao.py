import json
from pathlib import Path

ficheiro = Path("data/raw/deputados_individuais/104552.json")

with ficheiro.open("r", encoding="utf-8") as f:
    json_deputado = json.load(f)

dados = json_deputado["dados"]
status = dados["ultimoStatus"]

deputado = {
    "id": dados["id"],
    "nome": status["nome"],
    "partido": status["siglaPartido"],
    "uf": status["siglaUf"],
    "legislatura": status["idLegislatura"],
    "email": status["email"],
    "url_foto": status["urlFoto"],
    "municipio_nascimento": dados["municipioNascimento"],
    "uf_nascimento": dados["ufNascimento"],
    "escolaridade": dados["escolaridade"],
    "condicao_eleitoral": status["condicaoEleitoral"],
    "situacao_parlamentar": status["situacao"],
}

print(deputado)