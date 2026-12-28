-- DISTINCT — Cidades e estados
-- ---------------------------------------------------------------------------
-- Objetivo : eliminar repetições em uma coluna ou em um par de colunas.
--
-- Contexto : uma transportadora quer mapear os destinos da clientela.
--
-- Entrada  : tabela clientes com cidades repetidas, inclusive em estados
--            diferentes.
--
-- Tarefa   : 1) Liste os estados distintos.
--            2) Liste os nomes de cidades distintos.
--            3) Liste as combinações distintas de cidade e estado.
--
-- Saída    : três listas sem repetições. Na última, preserve as cidades de
--            mesmo nome que ficam em estados diferentes.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    cidade TEXT,
    estado CHAR(2)
);

INSERT INTO clientes VALUES
    (1, 'Annie', 'Cuiabá', 'MT'),
    (2, 'Bertholdt', 'Bom Jesus', 'PI'),
    (3, 'Connie', 'Cuiabá', 'MT'),
    (4, 'Dina', 'Bom Jesus', 'RS'),
    (5, 'Historia', 'Várzea Grande', 'MT'),
    (6, 'Floch', 'Bom Jesus', 'PI'),
    (7, 'Pieck', 'Porto Alegre', 'RS'),
    (8, 'Hannes', 'Teresina', 'PI');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT DISTINCT estado FROM clientes;

SELECT DISTINCT cidade FROM clientes;

SELECT DISTINCT cidade, estado FROM clientes;
