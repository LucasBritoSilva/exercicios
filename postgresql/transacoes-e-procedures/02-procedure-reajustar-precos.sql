-- Procedure — Reajustar preços
-- ---------------------------------------------------------------------------
-- Objetivo : criar, chamar e excluir uma procedure que altera dados.
--
-- Contexto : uma loja de artigos de futebol recebeu uma nova tabela de
--            preços do fornecedor de uniformes. As demais categorias
--            continuam com os mesmos preços.
--
-- Entrada  : tabela produtos no esquema treino_58_02, com nome, categoria e
--            preço atual.
--
-- Tarefa   : 1) Crie no esquema de treino a procedure
--               reajustar_precos_categoria. Receba o nome da categoria e o
--               percentual de reajuste e atualize somente os preços dessa
--               categoria.
--            2) Use CALL para aumentar em 10% os preços de Uniformes.
--            3) Confira os preços de todos os produtos e compare com os
--               valores iniciais.
--            4) Exclua somente a procedure criada, indicando sua assinatura.
--
-- Saída    : todos os produtos de Uniformes devem refletir o aumento uma
--            única vez. Os demais preços devem ficar intactos. A tabela deve
--            manter os reajustes depois da exclusão da procedure.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Use uma sessão própria em um banco de treino. Confira se treino_58_02
-- está livre. Se já existir, escolha outro nome em todo o exercício.
-- Execute a criação do esquema separadamente. Só prossiga se der certo.
-- Indique o esquema antes do nome de cada objeto desta atividade.

CREATE SCHEMA treino_58_02;

CREATE TABLE treino_58_02.produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    categoria TEXT,
    preco NUMERIC(10, 2)
);

INSERT INTO treino_58_02.produtos VALUES
    (1, 'Calção', 'Uniformes', 40.00),
    (2, 'Cones de treino', 'Treino', 40.00),
    (3, 'Meião', 'Uniformes', 25.50),
    (4, 'Garrafa de água', 'Hidratação', 18.00),
    (5, 'Camisa de goleiro', 'Uniformes', 120.00),
    (6, 'Escada de agilidade', 'Treino', 45.90);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
