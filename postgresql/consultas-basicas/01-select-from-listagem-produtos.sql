-- Listagem de produtos
-- ---------------------------------------------------------------------------
-- Objetivo : selecionar todas as colunas ou apenas parte delas com SELECT e
--            FROM.
--
-- Contexto : a loja precisa conferir o cadastro e preparar duas listas para a
--            equipe.
--
-- Entrada  : tabela produtos com código, nome, categoria, preço e estoque.
--
-- Tarefa   : 1) Consulte todos os dados dos produtos.
--            2) Liste apenas o nome e o preço.
--            3) Liste o nome, a categoria e a quantidade em estoque.
--
-- Saída    : três listagens com os mesmos produtos e as colunas pedidas, na
--            ordem indicada.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    categoria TEXT,
    preco NUMERIC(10, 2),
    estoque INTEGER
);

INSERT INTO produtos VALUES
    (101, 'Mouse sem fio', 'Informática', 79.90, 12),
    (102, 'Caderno pautado', 'Papelaria', 18.50, 40),
    (103, 'Suporte de monitor', 'Informática', 115.00, 0),
    (104, 'Luminária de mesa', 'Iluminação', 92.00, 5),
    (105, 'Caneta azul', 'Papelaria', 3.50, 86);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM produtos
SELECT nome, preco FROM produtos
<<<<<<< HEAD
SELECT nome, categoria, estoque FROM produtos
=======
SELECT nome, categoria, estoque FROM produtos
>>>>>>> 942bee9 (adicionando exercicios)
