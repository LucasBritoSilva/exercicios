-- RIGHT JOIN e FULL JOIN — Conciliação de cadastros
-- ---------------------------------------------------------------------------
-- Objetivo : comparar cadastros que têm registros exclusivos em ambos os
--            lados.
--
-- Contexto : o estoque e a loja virtual mantêm catálogos independentes. O
--            mesmo produto pode ter descrições diferentes.
--
-- Entrada  : tabelas estoque e loja_virtual. O código identifica o produto
--            nos dois sistemas.
--
-- Tarefa   : 1) Mantenha estoque à esquerda e loja_virtual à direita. Use
--               RIGHT JOIN para conferir todos os produtos da loja virtual.
--            2) Use FULL JOIN para incluir também os produtos encontrados
--               apenas no estoque.
--
-- Saída    : código e descrição de cada sistema lado a lado, com cabeçalhos
--            distintos. Os campos sem correspondência devem ficar nulos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE estoque (
    codigo TEXT PRIMARY KEY,
    descricao TEXT
);

INSERT INTO estoque VALUES
    ('A10', 'Cabo de rede 2 m'),
    ('A20', 'Adaptador USB'),
    ('B10', 'Suporte de mesa'),
    ('C30', 'Fone com microfone'),
    ('D40', 'Filtro de linha');

CREATE TEMP TABLE loja_virtual (
    codigo TEXT PRIMARY KEY,
    descricao TEXT
);

INSERT INTO loja_virtual VALUES
    ('A10', 'Cabo Ethernet 2 m'),
    ('B10', 'Suporte de mesa'),
    ('B15', 'Suporte de parede'),
    ('C30', 'Headset'),
    ('E50', 'Adaptador USB');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
