-- LIMIT — Prévia de catálogo
-- ---------------------------------------------------------------------------
-- Objetivo : limitar a quantidade de registros de uma consulta.
--
-- Contexto : a equipe de design de uma loja do Corinthians quer testar o
--            catálogo com uma amostra de produtos. Os preços são fictícios.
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
    (1, 'Boné do Corinthians', 'Vestuário', 65.90),
    (2, 'Bandeira alvinegra', 'Arquibancada', 42.00),
    (3, 'Copo térmico', 'Cozinha', 39.50),
    (4, 'Camisa infantil', 'Vestuário', 54.00),
    (5, 'Cartela de adesivos', 'Colecionáveis', 6.00),
    (6, 'Faixa da Fiel', 'Arquibancada', 14.80),
    (7, 'Par de meias', 'Vestuário', 32.00),
    (8, 'Jogo de canecas', 'Cozinha', 98.00),
    (9, 'Miniatura da Neo Química Arena', 'Colecionáveis', 28.50),
    (10, 'Cachecol listrado', 'Vestuário', 39.50);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT nome, categoria, preco FROM produtos LIMIT 3;
