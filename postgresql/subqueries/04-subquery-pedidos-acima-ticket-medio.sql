-- Pedidos acima do ticket médio
-- ---------------------------------------------------------------------------
-- Objetivo : combinar subqueries e agregações para comparar totais por
--            pedido.
--
-- Contexto : uma distribuidora de livros quer destacar os pedidos das
--            livrarias que superaram o ticket médio do dia.
--
-- Entrada  : tabela itens_pedido com uma linha por item, quantidade e preço
--            de uma unidade. Os pedidos têm números diferentes de itens.
--
-- Tarefa   : identifique com subqueries os pedidos cujo valor total superou o
--            ticket médio. Considere todas as unidades compradas. Cada pedido
--            tem o mesmo peso na média, independentemente do número de itens.
--
-- Saída    : código e valor total de cada pedido acima da média, uma única
--            vez. Não use a média dos itens como referência.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE itens_pedido (
    pedido_id INTEGER,
    item INTEGER,
    quantidade INTEGER,
    preco_unitario NUMERIC(10, 2),
    PRIMARY KEY (pedido_id, item)
);

INSERT INTO itens_pedido VALUES
    (1, 1, 2, 50.00),
    (2, 1, 2, 90.00),
    (2, 2, 1, 120.00),
    (3, 1, 1, 100.00),
    (3, 2, 2, 30.00),
    (3, 3, 1, 40.00),
    (4, 1, 2, 200.00),
    (4, 2, 3, 80.00),
    (4, 3, 2, 50.00),
    (4, 4, 1, 60.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
