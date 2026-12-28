-- CRUD — Gerenciamento de produtos
-- ---------------------------------------------------------------------------
-- Objetivo : praticar INSERT, UPDATE e DELETE em registros identificados pelo
--            código.
--
-- Contexto : uma loja de Trost recebeu material de orientação para o treino
--            dos cadetes e precisa atualizar os preços e o estoque.
--
-- Entrada  : tabela temporária produtos com código, nome, preço, estoque e
--            situação.
--
-- Tarefa   : 1) Cadastre dois produtos ativos. O código 105 é uma bússola de
--               R$ 6,50, com 30 unidades. O código 106 é uma lanterna de
--               R$ 14,90, com 12 unidades.
--            2) Altere o preço do produto 101 para R$ 19,90.
--            3) Ajuste o estoque do produto 102 para 45 unidades.
--            4) Mude a situação do produto 103 para Inativo.
--            5) Exclua somente o produto 104.
--            6) Consulte todas as colunas para conferir o cadastro final.
--
-- Saída    : cinco produtos. Os códigos 105 e 106 devem manter os dados
--            informados no cadastro. Nos códigos 101, 102 e 103, apenas o
--            campo indicado deve mudar. O código 104 deve estar ausente.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    preco NUMERIC(10, 2),
    estoque INTEGER,
    situacao TEXT
);

INSERT INTO produtos VALUES
    (101, 'Mapa das muralhas', 17.50, 20, 'Ativo'),
    (102, 'Lápis de carvão', 3.90, 18, 'Ativo'),
    (103, 'Estojo de mapas', 24.90, 8, 'Ativo'),
    (104, 'Apito', 4.50, 0, 'Inativo');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
