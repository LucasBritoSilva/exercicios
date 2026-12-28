-- Subquery SELECT — Comparação de preços
-- ---------------------------------------------------------------------------
-- Objetivo : apresentar uma medida geral junto dos valores individuais com
--            uma subquery no SELECT.
--
-- Contexto : a equipe de compras quer comparar cada preço com a média do
--            catálogo.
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
    (1, 'Cabo HDMI', 35.00),
    (2, 'Adaptador', 35.00),
    (3, 'Mouse', 80.00),
    (4, 'Teclado', 150.00),
    (5, 'Fone', 120.00),
    (6, 'Microfone', 180.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
