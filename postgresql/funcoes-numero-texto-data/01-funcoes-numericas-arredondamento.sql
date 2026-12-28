-- Funções numéricas — Arredondamento
-- ---------------------------------------------------------------------------
-- Objetivo : comparar CEILING, FLOOR, ROUND e TRUNC em números positivos e
--            negativos.
--
-- Contexto : uma equipe de medição precisa comparar os efeitos de diferentes
--            regras de arredondamento.
--
-- Entrada  : tabela medicoes com valores do tipo NUMERIC e quatro casas
--            decimais.
--
-- Tarefa   : 1) Mostre o valor original e os resultados das quatro funções
--               para obter valores inteiros.
--            2) Na mesma consulta, inclua o arredondamento e o truncamento
--               para duas casas decimais.
--
-- Saída    : uma linha por medição, com sete colunas identificadas. Compare
--            em especial os pares de sinais opostos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE medicoes (
    valor NUMERIC(10, 4)
);

INSERT INTO medicoes VALUES
    (12.3456),
    (-12.3456),
    (8.5000),
    (-8.5000),
    (2.9950),
    (-2.9950),
    (0.0049),
    (-0.0049),
    (7.0000),
    (0.0000);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
