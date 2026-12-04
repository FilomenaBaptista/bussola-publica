# Bússola Pública

Projecto de Engenharia e Análise de Dados sobre a actividade parlamentar brasileira. O objectivo é recolher dados abertos da Câmara dos Deputados, preservar as respostas de origem, transformá-las em conjuntos consistentes e disponibilizá-las para análise.

## O que o projecto faz

O trabalho está organizado num fluxo ETL (extracção, transformação e carga):

1. **Extracção por API** — recolha paginada da lista de deputados e obtenção de dados individuais.
2. **Camada Raw** — preservação das respostas originais em JSON para rastreabilidade e reprocessamento.
3. **Transformação e enriquecimento** — limpeza, normalização e combinação dos dados individuais em datasets tabulares.
4. **Qualidade e validação** — verificações de registos, IDs, duplicados, campos ausentes e integridade entre deputados e votações.
5. **Persistência** — preparação de CSVs analíticos e carga relacional em PostgreSQL.
6. **Exploração e consumo** — análise de votações, correspondência entre deputados e votos e produção de indicadores para BI.

O repositório já contém scripts e dados de trabalho para várias destas etapas. A automação ponta a ponta, a modelação analítica consolidada e os dashboards devem ser tratados como etapas a completar, não como funcionalidades já entregues.

## Competências e conceitos demonstrados

- Engenharia e arquitectura de dados em camadas Raw e Processed.
- Integração e consumo de APIs REST, incluindo paginação.
- Construção de processos ETL com Python e Pandas.
- Modelação de datasets para análise e integração de fontes.
- Qualidade, validação e integridade referencial dos dados.
- Bases de dados relacionais e carga em PostgreSQL.
- Exploração de dados e preparação de indicadores para Business Intelligence.

## Estrutura

- `src/extraction/` — extração paginada dos deputados.
- `src/transformation/` — transformação dos ficheiros individuais em CSV.
- `src/database/` — ligação e carga para PostgreSQL.
- `src/exploration/` — exploração e validação de deputados e votações.
- `src/validation/` — verificações de integridade entre conjuntos de dados.
- `data/raw/` — respostas originais e ficheiros individuais.
- `data/processed/` — conjuntos preparados para análise e carga.
- `docs/` — documentação do modelo e dos processos.

## O que falta para fechar o ciclo

As prioridades seguintes ajudam a transformar os scripts existentes num produto analítico reproduzível:

1. **Pipeline reproduzível** — definir uma sequência única de execução, parâmetros e dependências entre etapas; acrescentar registos de execução, tratamento de falhas e reexecução segura.
2. **Actualização incremental** — guardar a data de recolha e a origem de cada lote, detectar alterações e evitar recolhas completas desnecessárias.
3. **Modelo relacional e analítico** — documentar chaves e relações para deputados, votações e votos; separar dimensões e factos se isso servir os indicadores pretendidos.
4. **Correspondência verificável** — formalizar a chave de ligação deputado-voto, medir correspondências e não correspondências e encaminhar casos sem ID válido para revisão.
5. **Qualidade e governança** — definir regras e limites de aceitação, registar resultados por execução, documentar significado, origem, actualidade e limitações dos campos.
6. **BI e consumo** — criar indicadores com definições explícitas e um dashboard que consuma dados validados, indicando a data da última actualização.
7. **Documentação operacional** — manter instruções de configuração, esquema SQL e um catálogo dos comandos suportados actualizados com o código.

Estas são recomendações de evolução. Nem todas estão implementadas no estado actual do repositório.

## Requisitos

- Python 3.10 ou superior.
- PostgreSQL apenas para executar os scripts de carga ou as validações que consultam a base de dados.

Instale as dependências num ambiente virtual:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Em Linux ou macOS, active o ambiente com `source .venv/bin/activate`.

## Fluxo de deputados

Execute os comandos a partir da raiz do repositório, para que os caminhos usados pelos scripts apontem para as pastas correctas:

```powershell
python -m src.extraction.deputados.extract_deputados
python -m src.transformation.deputados.transform_deputados_individuais
```

A extração da lista guarda as páginas em `data/raw/deputados/`. A transformação lê os JSON numéricos de `data/raw/deputados_individuais/` e produz `data/processed/deputados_transformados.csv` e `data/processed/erros_transformacao.json`. A recolha individual é uma etapa separada; confirme que os respectivos JSON foram obtidos antes de executar a transformação.

Os restantes scripts em `src/` são tarefas independentes. Consulte os documentos em `docs/` e verifique os caminhos de entrada e saída antes de os executar.

## Base de dados

Para carregar dados, configure as variáveis `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` e `DB_PASSWORD` num ficheiro `.env` local, ignorado pelo Git. Prepare a tabela conforme o esquema SQL e a documentação em `docs/load_deputados.md`, depois execute:

```powershell
python -m src.database.load_deputados
```

O carregamento actualiza os registos existentes com o mesmo identificador. Confirme que a tabela corresponde às colunas do CSV antes de executar.

## Dados e credenciais

Os ficheiros em `data/` podem ser grandes e conter dados recolhidos da fonte. Reveja o conteúdo e o tamanho antes de os adicionar ao controlo de versões. Não partilhe o `.env` nem coloque credenciais no repositório.

## Documentação

- [Dicionário de dados](docs/dicionario_dados.md)
- [Transformação de deputados](docs/transformacao_deputados.md)
- [Carga para PostgreSQL](docs/load_deputados.md)
