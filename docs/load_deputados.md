# Documentação da Etapa Load — Bússola Pública

## 1. Objectivo

A etapa **Load (Carga)** tem como objectivo armazenar os dados previamente extraídos e transformados na base de dados PostgreSQL, disponibilizando-os para consultas, análises e futuras aplicações do projecto Bússola Pública.

Nesta etapa, os dados dos deputados foram carregados a partir do dataset transformado, garantindo a correspondência entre as colunas do ficheiro CSV e a estrutura da tabela relacional.

## 2. Origem dos dados

Os dados utilizados na carga são provenientes do ficheiro:

`data/processed/deputados_transformados.csv`

Este ficheiro foi produzido na etapa anterior de Transformação, contendo 513 registos e 12 colunas.

## 3. Destino dos dados

Os dados foram armazenados na base de dados PostgreSQL, na tabela:

`deputados`

A tabela já existia com uma estrutura inicial de 7 colunas. Para suportar os dados resultantes da transformação, foi realizada uma migração para adicionar 5 novas colunas.

## 4. Estrutura da tabela

A tabela `deputados` possui actualmente 12 colunas:

| Coluna | Tipo de dados | Descrição |
|---|---|---|
| `id` | INTEGER | Identificador único do deputado |
| `nome` | VARCHAR(150) | Nome eleitoral do deputado |
| `sigla_partido` | VARCHAR(20) | Sigla do partido político |
| `sigla_uf` | CHAR(2) | Unidade federativa pela qual foi eleito |
| `id_legislatura` | INTEGER | Identificador da legislatura |
| `email` | VARCHAR(255) | Email do deputado |
| `url_foto` | TEXT | URL da fotografia do deputado |
| `municipio_nascimento` | VARCHAR(150) | Município de nascimento |
| `uf_nascimento` | CHAR(2) | Unidade federativa de nascimento |
| `escolaridade` | VARCHAR(100) | Nível de escolaridade |
| `condicao_eleitoral` | VARCHAR(50) | Condição eleitoral |
| `situacao_parlamentar` | VARCHAR(50) | Situação parlamentar actual |

A coluna `id` foi definida como chave primária, garantindo a identificação única de cada deputado.

## 5. Migração da estrutura da tabela

Como a tabela já existia na base de dados, foi utilizado o comando `ALTER TABLE` para adicionar as cinco novas colunas.

```sql
ALTER TABLE deputados
ADD COLUMN IF NOT EXISTS municipio_nascimento VARCHAR(150),
ADD COLUMN IF NOT EXISTS uf_nascimento CHAR(2),
ADD COLUMN IF NOT EXISTS escolaridade VARCHAR(100),
ADD COLUMN IF NOT EXISTS condicao_eleitoral VARCHAR(50),
ADD COLUMN IF NOT EXISTS situacao_parlamentar VARCHAR(50);
```

A utilização de `IF NOT EXISTS` permite evitar erros caso alguma das colunas já tenha sido adicionada anteriormente.

A migração foi executada com sucesso no PostgreSQL.

## 6. Script de carregamento

O processo de carga é implementado através do script:

`src/database/load_deputados.py`

O script utiliza Pandas para leitura e preparação do CSV e `psycopg2` para executar operações na base de dados PostgreSQL.

### 6.1. Leitura do dataset

O ficheiro transformado é carregado através do Pandas:

```python
df = pd.read_csv(CAMINHO_CSV)
```

### 6.2. Tratamento dos valores nulos

Durante a execução inicial, foi identificado um erro relacionado com valores que excediam o tamanho permitido por uma coluna `CHAR(2)`.

O problema estava relacionado com a representação de valores ausentes (`NaN`) pelo Pandas.

Para garantir que os valores ausentes fossem enviados correctamente para o PostgreSQL como `NULL`, foi utilizada a seguinte instrução:

```python
df = df.astype(object).where(pd.notnull(df), None)
```

Esta operação converte os valores ausentes em `None`, permitindo que o `psycopg2` os interprete como `NULL` no PostgreSQL.

Os valores em falta foram preservados, sem imputação ou criação de dados artificiais.

### 6.3. Inserção e actualização dos dados

O script utiliza o comando `INSERT INTO` para inserir os registos na tabela `deputados`.

Foi implementada a estratégia:

```sql
ON CONFLICT (id) DO UPDATE
```

Esta estratégia permite:

- Inserir um deputado caso o seu identificador ainda não exista;
- Actualizar os dados do deputado caso o identificador já esteja presente;
- Evitar duplicação de registos com o mesmo identificador;
- Manter os dados existentes actualizados com os valores do dataset transformado.

Esta abordagem é conhecida como **Upsert** — operação que combina inserção e actualização.

## 7. Conexão à base de dados

A conexão ao PostgreSQL é realizada através do módulo:

`src/database/connection.py`

A conexão utiliza a biblioteca `psycopg2` e as variáveis de ambiente definidas no ficheiro `.env`, incluindo os parâmetros de conexão:

- `DB_HOST`
- `DB_PORT`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`

A utilização de variáveis de ambiente permite manter as credenciais fora do código-fonte.

## 8. Execução do processo

O script de carga foi executado a partir da raiz do projecto utilizando:

```powershell
python -m src.database.load_deputados
```

A execução foi concluída com sucesso e apresentou o resultado:

```text
Total de deputados carregados: 513
```

## 9. Validação da carga

Após a execução do Load, foram realizadas consultas SQL no PostgreSQL para validar os dados carregados.

### 9.1. Contagem dos registos

```sql
SELECT COUNT(*) AS total_deputados
FROM deputados;
```

**Resultado:** 513 registos.

### 9.2. Verificação de duplicados

```sql
SELECT
    id,
    COUNT(*) AS quantidade
FROM deputados
GROUP BY id
HAVING COUNT(*) > 1;
```

**Resultado:** Nenhum registo retornado, indicando que não foram encontrados IDs duplicados.

### 9.3. Inspecção dos dados

Foi realizada uma consulta aos primeiros 10 registos para verificar visualmente o conteúdo da tabela e confirmar que os dados estavam a ser armazenados correctamente.

## 10. Resultados

| Indicador | Resultado |
|---|---:|
| Registos processados | 513 |
| Registos na tabela PostgreSQL | 513 |
| Colunas da tabela | 12 |
| IDs duplicados | 0 |
| Erros na execução final do Load | 0 |
| Estado da carga | Concluída com sucesso |

## 11. Conclusão

A etapa Load foi concluída com sucesso. Os 513 registos do dataset transformado foram carregados na tabela `deputados` do PostgreSQL.

A estrutura da tabela foi actualizada para suportar os 12 campos do dataset, os valores ausentes foram preservados como `NULL`, e a estratégia Upsert foi implementada para permitir a inserção e actualização de registos sem duplicação de identificadores.

Com a conclusão desta etapa, o projecto Bússola Pública possui um pipeline ETL funcional, composto pelas fases de Extract, Transform e Load, permitindo que os dados sejam armazenados de forma estruturada e disponibilizados para as próximas fases do projecto.