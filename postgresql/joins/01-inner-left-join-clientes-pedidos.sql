-- INNER JOIN e LEFT JOIN — Clientes e pedidos
-- ---------------------------------------------------------------------------
-- Objetivo : comparar quais clientes aparecem em cada tipo de junção.
--
-- Contexto : o atendimento precisa conferir pedidos e localizar clientes que
--            ainda não compraram.
--
-- Entrada  : tabelas clientes e pedidos. Cada pedido pertence a um cliente.
--
-- Tarefa   : 1) Use INNER JOIN para mostrar somente os clientes com pedidos.
--            2) Use LEFT JOIN para mostrar todos os clientes, inclusive os
--               que nunca fizeram pedidos.
--
-- Saída    : dois relatórios com nome do cliente, código do pedido e valor.
--            Preserve uma linha por pedido. No segundo relatório, deixe os
--            dados do pedido nulos para quem nunca comprou.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO clientes VALUES
    (1, 'Cecília'),
    (2, 'Ivo'),
    (3, 'Bia'),
    (4, 'Otávio'),
    (5, 'Vera');

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    cliente_id INTEGER REFERENCES clientes(codigo),
    valor NUMERIC(10, 2)
);

INSERT INTO pedidos VALUES
    (101, 3, 120.00),
    (102, 1, 89.90),
    (103, 5, 300.00),
    (104, 3, 210.00),
    (105, 1, 49.90),
    (106, 3, 120.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
