-- COUNT — Indicadores de clientes
-- ---------------------------------------------------------------------------
-- Objetivo : contar linhas, valores preenchidos e valores distintos.
--
-- Contexto : a equipe de atendimento precisa avaliar a cobertura do cadastro.
--
-- Entrada  : tabela clientes. Telefones ausentes estão registrados como NULL.
--
-- Tarefa   : use COUNT em quatro consultas independentes.
--            1) Conte todos os clientes.
--            2) Conte apenas os clientes ativos.
--            3) Conte os clientes com telefone cadastrado.
--            4) Conte as cidades distintas.
--
-- Saída    : quatro contagens identificadas. Clientes que compartilham um
--            telefone contam individualmente no terceiro indicador.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    situacao TEXT,
    telefone TEXT,
    cidade TEXT
);

INSERT INTO clientes VALUES
    (1, 'Historia', 'Ativo', '0000-0101', 'Cuiabá'),
    (2, 'Reiner', 'Inativo', NULL, 'Sinop'),
    (3, 'Sasha', 'Ativo', '0000-0103', 'Cuiabá'),
    (4, 'Connie', 'Ativo', NULL, 'Várzea Grande'),
    (5, 'Annie', 'Inativo', '0000-0105', 'Rondonópolis'),
    (6, 'Jean', 'Ativo', '0000-0101', 'Sinop'),
    (7, 'Ymir', 'Inativo', '0000-0107', 'Cuiabá'),
    (8, 'Armin', 'Ativo', '0000-0108', 'Sinop');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT COUNT(*) FROM clientes

SELECT COUNT(*) FROM clientes WHERE situacao = 'Ativo'

SELECT COUNT(telefone) FROM clientes

SELECT COUNT(DISTINCT cidade) FROM clientes