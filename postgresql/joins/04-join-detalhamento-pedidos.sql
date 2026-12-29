-- JOIN — Detalhamento de pedidos
-- ---------------------------------------------------------------------------
-- Objetivo : percorrer os relacionamentos entre quatro tabelas.
--
-- Contexto : o fornecedor das três divisões militares está separando os
--            suprimentos e precisa conferir o pedido 502.
--
-- Entrada  : tabelas divisoes, pedidos, produtos e itens_pedido. O preço
--            unitário registrado no item é o praticado na venda.
--
-- Tarefa   : 1) Liste o código do pedido, o nome da divisão, o nome do
--               produto, a quantidade adquirida e o preço unitário.
--            2) Repita o detalhamento apenas para o pedido 502.
--
-- Saída    : uma linha por item de pedido, mesmo que a divisão tenha feito
--            várias compras ou que o produto apareça em outros pedidos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE divisoes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO divisoes VALUES
    (1, 'Tropa de Exploração'),
    (2, 'Polícia Militar'),
    (3, 'Guarnição');

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    divisao_id INTEGER REFERENCES divisoes(codigo)
);

INSERT INTO pedidos VALUES
    (501, 1),
    (502, 3),
    (503, 2),
    (504, 3);

CREATE TEMP TABLE produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO produtos VALUES
    (21, 'Atadura'),
    (22, 'Cantil de alumínio'),
    (23, 'Ração de campanha'),
    (24, 'Mapa de Trost'),
    (25, 'Pederneira');

CREATE TEMP TABLE itens_pedido (
    pedido_id INTEGER REFERENCES pedidos(codigo),
    produto_id INTEGER REFERENCES produtos(codigo),
    quantidade INTEGER,
    preco_unitario NUMERIC(10, 2),
    PRIMARY KEY (pedido_id, produto_id)
);

INSERT INTO itens_pedido VALUES
    (501, 21, 4, 7.50),
    (501, 22, 2, 25.00),
    (502, 23, 3, 12.50),
    (502, 21, 2, 6.90),
    (502, 24, 1, 19.90),
    (503, 22, 1, 25.00),
    (504, 25, 1, 22.00),
    (504, 23, 5, 12.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    pedidos.codigo,
    divisoes.nome,
    produtos.nome,
    itens_pedido.quantidade,
    itens_pedido.preco_unitario
FROM itens_pedido
INNER JOIN pedidos
ON itens_pedido.pedido_id = pedidos.codigo
INNER JOIN divisoes
ON divisoes.codigo = pedidos.divisao_id
INNER JOIN produtos
ON itens_pedido.produto_id = produtos.codigo

SELECT
    pedidos.codigo,
    divisoes.nome,
    produtos.nome,
    itens_pedido.quantidade,
    itens_pedido.preco_unitario
FROM itens_pedido
INNER JOIN pedidos
ON itens_pedido.pedido_id = pedidos.codigo
INNER JOIN divisoes
ON divisoes.codigo = pedidos.divisao_id
INNER JOIN produtos
ON itens_pedido.produto_id = produtos.codigo
WHERE itens_pedido.pedido_id = '502'