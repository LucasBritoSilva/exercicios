-- LIMIT — Prévia de catálogo
-- ---------------------------------------------------------------------------
-- Objetivo : limitar a quantidade de registros de uma consulta.
--
-- Contexto : a equipe de design precisa de uma amostra para testar um
--            catálogo.
--
-- Entrada  : tabela produtos com dez itens.
--
-- Tarefa   : use LIMIT para exibir somente três produtos, com nome, categoria
--            e preço.
--
-- Saída    : três linhas. Qualquer seleção de três registros é válida, em
--            qualquer ordem.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    categoria TEXT,
    preco NUMERIC(10, 2)
);

INSERT INTO produtos VALUES
    (1, 'Garrafa térmica', 'Cozinha', 65.90),
    (2, 'Toalha de banho', 'Banho', 42.00),
    (3, 'Cesto de roupa', 'Lavanderia', 39.50),
    (4, 'Jogo de copos', 'Cozinha', 54.00),
    (5, 'Cabide', 'Organização', 6.00),
    (6, 'Saboneteira', 'Banho', 14.80),
    (7, 'Escorredor', 'Cozinha', 32.00),
    (8, 'Varal de chão', 'Lavanderia', 98.00),
    (9, 'Caixa com tampa', 'Organização', 28.50),
    (10, 'Jarra de vidro', 'Cozinha', 39.50);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM produtos LIMIT 3