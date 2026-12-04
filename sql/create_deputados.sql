
CREATE TABLE IF NOT EXISTS deputados (
    id INTEGER PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    sigla_partido VARCHAR(20) NOT NULL,
    sigla_uf CHAR(2) NOT NULL,
    id_legislatura INTEGER NOT NULL,
    email VARCHAR(255),
    url_foto TEXT,
    municipio_nascimento VARCHAR(150),
    uf_nascimento CHAR(2),
    escolaridade VARCHAR(100),
    condicao_eleitoral VARCHAR(50),
    situacao_parlamentar VARCHAR(50)
);
