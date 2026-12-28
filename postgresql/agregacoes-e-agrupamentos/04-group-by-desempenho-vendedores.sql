-- GROUP BY — Desempenho de vendedores
-- ---------------------------------------------------------------------------
-- Objetivo : combinar GROUP BY com várias funções de agregação.
--
-- Contexto : a gerência quer comparar o desempenho da equipe no fechamento da
--            semana.
--
-- Entrada  : tabela vendas com uma linha para cada venda realizada.
--
-- Tarefa   : agrupe as vendas por vendedor. Para cada pessoa, informe o nome,
--            a quantidade de vendas, o faturamento total, o valor médio e a
--            maior venda.
--
-- Saída    : uma linha por vendedor. Considere cada venda, inclusive quando
--            duas tiverem o mesmo valor.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE vendas (
    codigo INTEGER PRIMARY KEY,
    vendedor TEXT,
    valor NUMERIC(10, 2)
);

INSERT INTO vendas VALUES
    (101, 'Helena', 420.00),
    (102, 'Mateus', 230.50),
    (103, 'Iara', 930.00),
    (104, 'Helena', 420.00),
    (105, 'Mateus', 789.50),
    (106, 'Rafael', 150.00),
    (107, 'Helena', 180.00),
    (108, 'Iara', 270.00),
    (109, 'Mateus', 330.00),
    (110, 'Mateus', 450.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
