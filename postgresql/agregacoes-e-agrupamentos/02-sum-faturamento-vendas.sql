-- SUM — Faturamento de vendas
-- ---------------------------------------------------------------------------
-- Objetivo : somar valores com e sem filtro de situação.
--
-- Contexto : a bilheteria da Neo Química Arena precisa fechar o caixa de um
--            amistoso fictício entre Corinthians e Boca Juniors. Há vendas
--            de ingressos que foram canceladas durante o dia.
--
-- Entrada  : tabela vendas com o valor de cada operação, inclusive as
--            canceladas.
--
-- Tarefa   : use SUM em três consultas independentes.
--            1) Some os valores de todas as vendas registradas.
--            2) Apure o faturamento das vendas concluídas.
--            3) Calcule o valor total das vendas canceladas.
--
-- Saída    : três totais em reais. A soma dos dois últimos deve coincidir com
--            o primeiro.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE vendas (
    codigo INTEGER PRIMARY KEY,
    valor NUMERIC(10, 2),
    situacao TEXT
);

INSERT INTO vendas VALUES
    (1, 89.90, 'Concluída'),
    (2, 175.00, 'Cancelada'),
    (3, 240.10, 'Concluída'),
    (4, 89.90, 'Concluída'),
    (5, 60.50, 'Cancelada'),
    (6, 520.00, 'Concluída');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT SUM(valor) FROM vendas

SELECT SUM(valor) FROM vendas WHERE situacao = 'Concluída'

SELECT SUM(valor) FROM vendas WHERE situacao = 'Cancelada'