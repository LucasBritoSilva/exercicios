-- WHERE — Valores e datas de pedidos
-- ---------------------------------------------------------------------------
-- Objetivo : comparar números e datas, distinguindo limites estritos e
--            inclusivos.
--
-- Contexto : o setor financeiro precisa conferir quatro recortes do
--            histórico.
--
-- Entrada  : tabela pedidos com código, cliente, valor e data.
--
-- Tarefa   : 1) Consulte os pedidos acima de R$ 500,00.
--            2) Consulte os de valor menor ou igual a R$ 150,00.
--            3) Consulte os realizados depois de 15/03/2026.
--            4) Consulte os realizados exatamente em 15/03/2026.
--
-- Saída    : quatro consultas independentes. Mostre todos os campos dos
--            pedidos em cada uma.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    cliente TEXT,
    valor NUMERIC(10, 2),
    data_pedido DATE
);

INSERT INTO pedidos VALUES
    (101, 'Sasha', 500.00, '2026-03-14'),
    (102, 'Jean', 150.00, '2026-03-15'),
    (103, 'Ymir', 500.01, '2026-03-15'),
    (104, 'Sasha', 149.99, '2026-03-16'),
    (105, 'Reiner', 150.01, '2026-03-18'),
    (106, 'Historia', 730.00, '2026-02-27'),
    (107, 'Connie', 275.00, '2026-04-02');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM pedidos WHERE valor > 500;

SELECT * FROM pedidos WHERE valor <= 150;

SELECT * FROM pedidos WHERE data_pedido > '2026-03-15';

SELECT * FROM pedidos WHERE data_pedido = '2026-03-15';
