CREATE DATABASE protutoria;

USE protutoria;

CREATE TABLE professores (
    id INT NOT NULL,
    matricula VARCHAR(50) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    disciplina VARCHAR(50) NOT NULL,
    PRIMARY KEY (id)
);