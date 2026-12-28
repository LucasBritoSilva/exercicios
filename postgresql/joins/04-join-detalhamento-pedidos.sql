-- JOIN — Detalhamento de pedidos
-- ---------------------------------------------------------------------------
-- Objetivo : percorrer os relacionamentos entre quatro tabelas.
--
-- Contexto : a expedição precisa de uma lista de separação e quer conferir um
--            pedido específico.
--
-- Entrada  : tabelas clientes, pedidos, produtos e itens_pedido. O preço
--            unitário registrado no item é o praticado na venda.
--
-- Tarefa   : 1) Liste o código do pedido, o nome do cliente, o nome do
--               produto, a quantidade adquirida e o preço unitário.
--            2) Repita o detalhamento apenas para o pedido 502.
--
-- Saída    : uma linha por item de pedido, mesmo que o cliente tenha feito
--            várias compras ou que o produto apareça em outros pedidos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO clientes VALUES
    (1, 'Flora'),
    (2, 'Samuel'),
    (3, 'Renata');

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    cliente_id INTEGER REFERENCES clientes(codigo)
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
    (21, 'Pincel fino'),
    (22, 'Tela pequena'),
    (23, 'Tinta azul'),
    (24, 'Espátula'),
    (25, 'Paleta');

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
