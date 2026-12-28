-- Listagem de produtos
-- ---------------------------------------------------------------------------
-- Objetivo : selecionar todas as colunas ou apenas parte delas com SELECT e
--            FROM.
--
-- Contexto : o depósito de Trost abastece a Tropa de Exploração. Antes da
--            próxima expedição, a equipe quer conferir o cadastro, os preços
--            e as quantidades disponíveis.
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
    (101, 'Cilindro de gás', 'Equipamentos', 79.90, 12),
    (102, 'Mapa de Trost', 'Cartografia', 18.50, 40),
    (103, 'Estojo de lâminas', 'Equipamentos', 115.00, 0),
    (104, 'Lanterna de patrulha', 'Iluminação', 92.00, 5),
    (105, 'Lápis de carvão', 'Cartografia', 3.50, 86);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM produtos;

SELECT nome, preco FROM produtos;

SELECT nome, categoria, estoque FROM produtos;
