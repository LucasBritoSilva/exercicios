-- JOIN, GROUP BY e ORDER BY — Ranking de clientes
-- ---------------------------------------------------------------------------
-- Objetivo : agrupar pedidos por cliente e ordenar o relatório por dois
--            critérios.
--
-- Contexto : a loja quer identificar os clientes que mais gastaram no
--            trimestre.
--
-- Entrada  : tabelas clientes e pedidos. Todos os pedidos representam compras
--            concluídas.
--
-- Tarefa   : 1) Monte um ranking dos clientes com pelo menos um pedido.
--               Mostre nome, quantidade de pedidos e valor total gasto.
--            2) Ordene do maior para o menor gasto. Em caso de empate, use o
--               nome em ordem alfabética.
--
-- Saída    : uma linha por comprador, na ordem do ranking. Não é necessário
--            numerar as posições.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO clientes VALUES
    (1, 'Davi'),
    (2, 'Luana'),
    (3, 'Bia'),
    (4, 'Tiago'),
    (5, 'Marina'),
    (6, 'Caio');

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    cliente_id INTEGER REFERENCES clientes(codigo),
    valor NUMERIC(10, 2)
);

INSERT INTO pedidos VALUES
    (61, 1, 230.00),
    (62, 2, 350.00),
    (63, 3, 150.00),
    (64, 5, 180.00),
    (65, 1, 170.00),
    (66, 3, 100.00),
    (67, 2, 320.00),
    (68, 3, 150.00),
    (69, 6, 350.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
