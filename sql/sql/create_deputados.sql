CREATE TABLE deputados (
    id INTEGER PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    sigla_partido VARCHAR(20) NOT NULL,
    sigla_uf CHAR(2) NOT NULL,
    id_legislatura INTEGER NOT NULL,
    email VARCHAR(255),
    url_foto TEXT
);