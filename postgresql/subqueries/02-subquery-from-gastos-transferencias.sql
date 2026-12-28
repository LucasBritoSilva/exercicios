-- Subquery FROM — Gastos com transferências
-- ---------------------------------------------------------------------------
-- Objetivo : calcular uma média sobre resultados agrupados com uma subquery
--            no FROM.
--
-- Contexto : uma redação esportiva quer comparar os gastos em uma janela
--            fictícia de transferências. O número de contratações
--            varia de um clube para outro.
--
-- Entrada  : tabela transferencias com uma linha por contratação, o clube
--            comprador e o valor pago em milhares de reais.
--
-- Tarefa   : 1) Obtenha a média dos gastos totais dos clubes com uma
--               subquery no FROM.
--            2) Em outra consulta, obtenha a média dos valores das
--               transferências individuais para comparação.
--
-- Saída    : duas médias identificadas, em milhares de reais. Na primeira,
--            cada clube contribui uma vez. Na segunda, cada transferência
--            contribui uma vez.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE transferencias (
    codigo INTEGER PRIMARY KEY,
    clube TEXT,
    valor_mil_reais NUMERIC(10, 2)
);

INSERT INTO transferencias VALUES
    (1, 'Corinthians', 200.00),
    (2, 'River Plate', 150.00),
    (3, 'Benfica', 400.00),
    (4, 'Corinthians', 550.00),
    (5, 'Benfica', 250.00),
    (6, 'River Plate', 300.00),
    (7, 'Benfica', 500.00),
    (8, 'River Plate', 150.00),
    (9, 'Benfica', 200.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
