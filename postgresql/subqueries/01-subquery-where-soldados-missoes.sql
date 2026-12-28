-- Subquery WHERE — Soldados e missões
-- ---------------------------------------------------------------------------
-- Objetivo : usar uma subquery com IN na cláusula WHERE.
--
-- Contexto : o comando de Trost quer ouvir os soldados que já concluíram
--            alguma missão de reconhecimento.
--
-- Entrada  : tabelas soldados e missoes. Cada missão tem um responsável.
--            Há soldados sem missões, com missões canceladas ou com mais
--            de uma missão concluída.
--
-- Tarefa   : identifique os soldados responsáveis por pelo menos uma
--            missão concluída. Use uma subquery no WHERE com IN, sem
--            recorrer a JOIN.
--
-- Saída    : código e nome de cada soldado elegível, uma única vez. Uma
--            missão cancelada não invalida as que o soldado concluiu.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE soldados (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO soldados VALUES
    (1, 'Mikasa Ackerman'),
    (2, 'Jean Kirstein'),
    (3, 'Sasha Blouse'),
    (4, 'Connie Springer'),
    (5, 'Annie Leonhart'),
    (6, 'Historia Reiss');

CREATE TEMP TABLE missoes (
    codigo INTEGER PRIMARY KEY,
    soldado_id INTEGER REFERENCES soldados(codigo),
    situacao TEXT
);

INSERT INTO missoes VALUES
    (11, 1, 'Concluída'),
    (12, 2, 'Cancelada'),
    (13, 1, 'Concluída'),
    (14, 4, 'Cancelada'),
    (15, 4, 'Concluída'),
    (16, 5, 'Concluída'),
    (17, 2, 'Cancelada');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
