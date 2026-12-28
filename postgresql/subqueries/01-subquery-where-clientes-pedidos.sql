-- Subquery WHERE — Clientes e pedidos
-- ---------------------------------------------------------------------------
-- Objetivo : usar uma subquery com IN na cláusula WHERE.
--
-- Contexto : a loja quer convidar para uma pesquisa quem já concluiu uma
--            compra.
--
-- Entrada  : tabelas clientes e pedidos. Há clientes sem compras, com compras
--            canceladas ou com mais de uma compra concluída.
--
-- Tarefa   : identifique os clientes que têm pelo menos um pedido concluído.
--            Use uma subquery no WHERE com IN, sem recorrer a JOIN.
--
-- Saída    : código e nome de cada cliente elegível, uma única vez. Um
--            cancelamento não anula outras compras concluídas.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO clientes VALUES
    (1, 'Débora'),
    (2, 'Caíque'),
    (3, 'Paula'),
    (4, 'Sandro'),
    (5, 'Júlia'),
    (6, 'Rosa');

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    cliente_id INTEGER REFERENCES clientes(codigo),
    situacao TEXT
);

INSERT INTO pedidos VALUES
    (11, 1, 'Concluído'),
    (12, 2, 'Cancelado'),
    (13, 1, 'Concluído'),
    (14, 4, 'Cancelado'),
    (15, 4, 'Concluído'),
    (16, 5, 'Concluído'),
    (17, 2, 'Cancelado');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
