# Bússola Pública — Dicionário de Dados

## 1. Descrição do Projeto

O Bússola Pública é um projeto de dados que utiliza dados públicos disponibilizados pela API da Câmara dos Deputados do Brasil.

O objetivo desta fase é extrair, consolidar, transformar, validar e preparar os dados dos deputados para futuras análises e visualizações.

---

## 2. Fonte dos Dados

**Fonte:** API de Dados Abertos da Câmara dos Deputados

**Endpoint utilizado:**

`https://dadosabertos.camara.leg.br/api/v2/deputados`

**Tipo de dados:** JSON

**Dataset extraído:** Deputados

**Total de registos:** 513

---

## 3. Arquitetura de Dados

O projeto utiliza atualmente duas camadas de dados:

### Raw

Armazena os dados originais extraídos da API, preservando a estrutura e os valores recebidos da fonte.

### Processed

Armazena os dados transformados, agregados e preparados para análise.

---

# 4. Dataset: deputados.json

## Descrição

Dataset consolidado contendo os registos dos deputados extraídos da API da Câmara dos Deputados.

## Localização

`data/raw/consolidado/deputados.json`

## Formato

JSON

## Granularidade

Cada registo representa um deputado.

## Campos

| Campo | Tipo | Descrição |
|---|---|---|
| uri | String | URI do deputado na API |
| nome | String | Nome do deputado |
| siglaPartido | String | Sigla do partido político |
| uriPartido | String | URI do partido na API |
| siglaUf | String | Unidade Federativa representada |
| idLegislatura | Integer | Identificador da legislatura |
| urlFoto | String | URL da fotografia do deputado |
| email | String | Email institucional |

## Regras de qualidade

- Total de registos: 513
- IDs dos deputados únicos: 513
- Registos duplicados: 0
- Dataset consolidado validado

---

# 5. Dataset: deputados_por_estado.csv

## Descrição

Dataset agregado que apresenta a quantidade de deputados por Unidade Federativa e a respetiva representatividade percentual.

## Localização

`data/processed/deputados_por_estado.csv`

## Formato

CSV

## Granularidade

Cada registo representa uma Unidade Federativa (UF).

## Campos

| Campo | Tipo | Descrição |
|---|---|---|
| uf | String | Sigla da Unidade Federativa |
| quantidade_deputados | Integer | Quantidade de deputados da UF |
| percentagem_representatividade | Float | Percentagem da UF em relação ao total de deputados |

## Regras de qualidade

- Total de UFs: 27
- Total de deputados: 513
- Soma das percentagens: 100%
- Percentagens calculadas sobre o total de deputados

---

# 6. Dataset: deputados_por_partido.csv

## Descrição

Dataset agregado que apresenta a distribuição dos deputados por partido político.

## Localização

`data/processed/deputados_por_partido.csv`

## Formato

CSV

## Granularidade

Cada registo representa um partido político.

## Campos

| Campo | Tipo | Descrição |
|---|---|---|
| partido | String | Sigla do partido político |
| quantidade_deputados | Integer | Quantidade de deputados pertencentes ao partido |
| percentagem_representatividade | Float | Percentagem de representação do partido em relação ao total de deputados |

## Regras de qualidade

- Total de partidos: 21
- Total de deputados: 513
- Soma das percentagens arredondadas: 99,96%
- Diferença resultante do arredondamento individual das percentagens

---

# 7. Dataset: deputados_analitico.csv

## Descrição

Dataset individual preparado para análises exploratórias, cruzamentos de informação e futuras visualizações no Power BI.

## Localização

`data/processed/deputados_analitico.csv`

## Formato

CSV

## Granularidade

Cada registo representa um deputado.

## Campos

| Campo | Tipo | Descrição |
|---|---|---|
| id | Integer/String | Identificador do deputado extraído da URI |
| nome | String | Nome do deputado |
| partido | String | Sigla do partido político |
| uf | String | Unidade Federativa representada |
| legislatura | Integer | Identificador da legislatura |
| email | String | Email institucional |
| url_foto | String | URL da fotografia do deputado |

## Regras de qualidade

- Total de registos: 513
- IDs únicos: 513
- Total de UFs: 27
- Total de partidos: 21
- Campos obrigatórios preenchidos
- Dataset validado

---

# 8. Regras gerais de qualidade de dados

As seguintes validações foram realizadas durante o processo:

- Verificação da quantidade total de registos
- Verificação de IDs únicos
- Verificação de duplicados
- Verificação de campos obrigatórios
- Verificação da quantidade de UFs
- Verificação da quantidade de partidos
- Verificação da soma das percentagens
- Validação dos datasets após transformação

---

# 9. Próximas etapas

- Enriquecimento dos dados dos deputados através do endpoint individual
- Preparação de novos datasets
- Análises exploratórias adicionais
- Modelação de dados analíticos
- Criação de dashboards no Power BI
- Evolução do pipeline de dados
