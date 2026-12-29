-- JOIN, WHERE, GROUP BY e HAVING — Relatório comercial por categorias
-- ---------------------------------------------------------------------------
-- Objetivo : combinar quatro tabelas, filtros, agrupamento e ordenação.
--
-- Contexto : uma loja que equipa escritórios avalia quais categorias
--            atingiram as duas metas comerciais de março de 2026.
--
-- Entrada  : tabelas categorias, produtos, pedidos e itens_pedido. Cada item
--            informa a quantidade vendida e o preço de uma unidade.
--
-- Tarefa   : 1) Considere somente os pedidos concluídos em março de 2026.
--            2) Apure o número de unidades vendidas e o faturamento por
--               categoria. Considere todas as unidades de cada item pelo
--               preço da venda.
--            3) Mostre apenas categorias com pelo menos dez unidades vendidas
--               e faturamento de R$ 1.000,00 ou mais.
--            4) Ordene pelo faturamento, do maior para o menor.
--
-- Saída    : uma linha por categoria aprovada, com nome, unidades vendidas e
--            faturamento. Um pedido pode contribuir para várias categorias.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE categorias (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO categorias VALUES
    (1, 'Áudio'),
    (2, 'Cadeiras'),
    (3, 'Papelaria'),
    (4, 'Iluminação'),
    (5, 'Acessórios');

CREATE TEMP TABLE produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    categoria_id INTEGER REFERENCES categorias(codigo)
);

INSERT INTO produtos VALUES
    (11, 'Fone de ouvido', 1),
    (12, 'Caixa de som', 1),
    (21, 'Cadeira giratória', 2),
    (31, 'Caderno', 3),
    (41, 'Luminária', 4),
    (42, 'Abajur', 4),
    (51, 'Mochila', 5);

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    data_pedido DATE,
    situacao TEXT
);

INSERT INTO pedidos VALUES
    (101, '2026-02-28', 'Concluído'),
    (102, '2026-03-01', 'Concluído'),
    (103, '2026-03-12', 'Concluído'),
    (104, '2026-03-19', 'Cancelado'),
    (105, '2026-03-31', 'Concluído'),
    (106, '2026-04-01', 'Concluído'),
    (107, '2026-02-22', 'Cancelado');

CREATE TEMP TABLE itens_pedido (
    pedido_id INTEGER REFERENCES pedidos(codigo),
    produto_id INTEGER REFERENCES produtos(codigo),
    quantidade INTEGER,
    preco_unitario NUMERIC(10, 2),
    PRIMARY KEY (pedido_id, produto_id)
);

INSERT INTO itens_pedido VALUES
    (101, 51, 5, 150.00),
    (102, 11, 6, 80.00),
    (102, 21, 4, 450.00),
    (102, 41, 5, 120.00),
    (103, 31, 15, 30.00),
    (103, 42, 3, 200.00),
    (103, 51, 6, 150.00),
    (104, 21, 3, 450.00),
    (104, 11, 2, 80.00),
    (105, 12, 4, 130.00),
    (105, 21, 5, 450.00),
    (105, 41, 4, 110.00),
    (106, 31, 20, 30.00),
    (107, 42, 8, 180.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    *
FROM pedidos
WHERE data_pedido >= '2026-03-01' AND data_pedido <= '2026-03-31' AND situacao = 'Concluído'


SELECT
    categorias.nome AS "Nome",
    SUM(itens_pedido.quantidade) AS "Quantidade",
    SUM(itens_pedido.quantidade * itens_pedido.preco_unitario) AS "Faturamento"
FROM categorias
INNER JOIN produtos
    ON categorias.codigo = produtos.categoria_id
INNER JOIN itens_pedido
    ON produtos.codigo = itens_pedido.produto_id
INNER JOIN pedidos
    ON itens_pedido.pedido_id = pedidos.codigo
WHERE pedidos.situacao = 'Concluído'
GROUP BY categorias.codigo, categorias.nome;


SELECT
    categorias.nome
FROM categorias
INNER JOIN produtos
    ON categorias.codigo = produtos.categoria_id
INNER JOIN itens_pedido
    ON produtos.codigo = itens_pedido.produto_id
INNER JOIN pedidos
    ON pedidos.codigo = itens_pedido.pedido_id
WHERE pedidos.situacao = 'Concluído'
GROUP BY categorias.nome
HAVING SUM(itens_pedido.quantidade) >= 10
    AND SUM(itens_pedido.quantidade * itens_pedido.preco_unitario) >= 1000


SELECT
    produtos.nome,
    categorias.nome,
    SUM(itens_pedido.quantidade * itens_pedido.preco_unitario)
FROM produtos
INNER JOIN categorias
    ON categorias.codigo = produtos.categoria_id
INNER JOIN itens_pedido
    ON produtos.codigo = itens_pedido.produto_id
INNER JOIN pedidos
    ON pedidos.codigo = itens_pedido.pedido_id
WHERE pedidos.situacao = 'Concluído'
GROUP BY produtos.codigo, produtos.nome, categorias.nome
ORDER BY SUM(itens_pedido.quantidade * itens_pedido.preco_unitario) DESC;