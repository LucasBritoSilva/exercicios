-- WHERE — Categoria de produtos
-- ---------------------------------------------------------------------------
-- Objetivo : comparar valores de texto com WHERE.
--
-- Contexto : uma papelaria separa produtos para duas vitrines.
--
-- Entrada  : tabela produtos com código, nome e categoria.
--
-- Tarefa   : 1) Liste os produtos da categoria Papelaria.
--            2) Em outra consulta, liste os produtos que não pertencem à
--               categoria Informática.
--
-- Saída    : código, nome e categoria de cada produto selecionado em cada
--            lista.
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
    (11, 'Caderno', 'Papelaria'),
    (12, 'Mouse', 'Informática'),
    (13, 'Chaveiro', 'Presentes'),
    (14, 'Bloco de notas', 'Papelaria'),
    (15, 'Cabo USB', 'Informática'),
    (16, 'Caneca', 'Presentes'),
    (17, 'Pasta', 'Papelaria');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM produtos WHERE categoria = 'Papelaria';

SELECT * FROM produtos WHERE categoria != 'Informática';