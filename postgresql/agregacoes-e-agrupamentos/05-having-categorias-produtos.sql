-- HAVING — Categorias de produtos
-- ---------------------------------------------------------------------------
-- Objetivo : filtrar grupos pela quantidade de registros.
--
-- Contexto : o catálogo reserva uma página própria para cada categoria com
--            pelo menos três produtos.
--
-- Entrada  : tabela produtos com uma linha por item do catálogo.
--
-- Tarefa   : conte os produtos de cada categoria e use HAVING para manter
--            apenas as categorias que têm direito a uma página.
--
-- Saída    : nome da categoria e quantidade de produtos, uma linha por
--            categoria selecionada.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    categoria TEXT
);

INSERT INTO produtos VALUES
    (1, 'Caneta', 'Papelaria'),
    (2, 'Teclado', 'Informática'),
    (3, 'Caderno', 'Papelaria'),
    (4, 'Copo', 'Cozinha'),
    (5, 'Mouse', 'Informática'),
    (6, 'Lápis', 'Papelaria'),
    (7, 'Garrafa', 'Cozinha'),
    (8, 'Monitor', 'Informática'),
    (9, 'Luminária', 'Iluminação'),
    (10, 'Borracha', 'Papelaria');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
