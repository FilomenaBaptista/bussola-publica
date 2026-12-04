# Bússola Pública — Documentação da Transformação de Deputados

## 1. Objectivo

A etapa de Transformation tem como objectivo transformar os dados RAW dos deputados, provenientes da API da Câmara dos Deputados do Brasil, num dataset tabular estruturado, consistente e preparado para análises posteriores e carregamento na camada de dados.

## 2. Origem dos dados

- **Camada de origem:** RAW
- **Directório:** `data/raw/deputados_individuais/`
- **Formato:** JSON
- **Origem dos dados:** API de Dados Abertos da Câmara dos Deputados
- **Quantidade de ficheiros processados:** 513

Cada ficheiro JSON contém os dados de um deputado. Os dados encontram-se organizados dentro da chave `dados`, e as informações parlamentares mais recentes estão dentro do objecto `ultimoStatus`.

## 3. Processo de transformação

O processo foi desenvolvido em Python e utiliza as bibliotecas:

- `json` — leitura dos ficheiros JSON;
- `pandas` — criação e organização do dataset;
- `pathlib` — gestão dos caminhos dos ficheiros.

O processo executa as seguintes operações:

1. Identifica os ficheiros JSON individuais cujo nome corresponde a um ID numérico.
2. Lê cada ficheiro RAW.
3. Acede à estrutura `dados`.
4. Acede ao objecto `ultimoStatus`.
5. Extrai os campos seleccionados.
6. Organiza os registos numa lista de dicionários.
7. Converte os registos num DataFrame Pandas.
8. Exporta o dataset transformado para CSV.
9. Regista eventuais erros de transformação num ficheiro JSON.

## 4. Campos do dataset transformado

| Campo | Descrição |
|---|---|
| `id` | Identificador do deputado |
| `nome` | Nome parlamentar |
| `partido` | Sigla do partido |
| `uf` | Estado pelo qual o deputado exerce o mandato |
| `legislatura` | Número da legislatura |
| `email` | Email disponibilizado na fonte |
| `url_foto` | URL da fotografia do deputado |
| `municipio_nascimento` | Município de nascimento |
| `uf_nascimento` | Estado de nascimento |
| `escolaridade` | Nível de escolaridade |
| `condicao_eleitoral` | Condição eleitoral |
| `situacao_parlamentar` | Situação parlamentar |

## 5. Tratamento dos dados

Durante a transformação:

- Foram seleccionados apenas os campos relevantes para o dataset analítico.
- Os campos aninhados foram acedidos através das estruturas `dados` e `ultimoStatus`.
- Os ficheiros de relatório foram excluídos do processamento através do filtro de nomes numéricos.
- Os valores ausentes foram mantidos como nulos, sem imputação artificial.
- O CPF e outros campos pessoais não necessários para a análise foram excluídos.
- Não foram alterados os ficheiros da camada RAW.

## 6. Resultado da transformação

| Indicador | Resultado |
|---|---:|
| Ficheiros identificados | 513 |
| Registos transformados | 513 |
| Erros de transformação | 0 |
| Linhas | 513 |
| Colunas | 12 |
| Dimensão final | 513 × 12 |

## 7. Validação e qualidade dos dados

Foram realizadas as seguintes verificações:

| Verificação | Resultado |
|---|---|
| Dimensão esperada | PASSOU |
| IDs únicos | PASSOU |
| Linhas duplicadas | PASSOU |
| Ausência de duplicados | PASSOU |
| Transformação de todos os ficheiros | PASSOU |
| Erros de transformação | 0 |

### 7.1 Valores nulos

| Campo | Valores nulos |
|---|---:|
| `email` | 513 |
| `uf_nascimento` | 1 |
| `escolaridade` | 5 |
| Restantes campos | 0 |

Os valores nulos foram preservados. Não foram inventados ou imputados valores para preencher informação ausente na fonte.

## 8. Ficheiros produzidos

### Dataset transformado

`data/processed/deputados_transformados.csv`

### Relatório de erros

`data/processed/erros_transformacao.json`

O relatório de erros foi gerado durante o processo de transformação. Na execução final, não foram registados erros.

## 9. Script utilizado

`src/transformation/transform_deputados_individuais.py`

## 10. Conclusão

A transformação dos dados individuais dos deputados foi concluída com sucesso. Os 513 ficheiros RAW foram processados, originando um dataset com 513 registos e 12 colunas.

O dataset passou pelas verificações estruturais de dimensão, unicidade de IDs e duplicados. Os valores ausentes foram identificados e preservados, mantendo a integridade dos dados de origem.

O dataset encontra-se preparado para as etapas seguintes do pipeline de Engenharia de Dados.