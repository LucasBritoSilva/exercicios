-- Subquery SELECT — Comparação de preços
-- ---------------------------------------------------------------------------
-- Objetivo : apresentar uma medida geral junto dos valores individuais com
--            uma subquery no SELECT.
--
-- Contexto : a comissão técnica de uma escolinha de futebol quer comparar
--            o preço de cada material de treino com a média do catálogo
--            do fornecedor.
--
-- Entrada  : tabela produtos com preços variados.
--
-- Tarefa   : exiba o nome e o preço de cada produto. Inclua na mesma linha o
--            preço médio de todos os produtos, obtido por uma subquery na
--            cláusula SELECT.
--
-- Saída    : uma linha por produto, com a mesma média geral em todas as
--            linhas. Preserve produtos com preços iguais.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    preco NUMERIC(10, 2)
);

INSERT INTO produtos VALUES
    (1, 'Apito', 35.00),
    (2, 'Braçadeira de capitão', 35.00),
    (3, 'Par de caneleiras', 80.00),
    (4, 'Bola de campo', 150.00),
    (5, 'Colete de treino', 120.00),
    (6, 'Par de luvas de goleiro', 180.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
