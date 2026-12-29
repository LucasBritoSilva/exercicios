-- WHERE e HAVING — Desempenho de vendedores
-- ---------------------------------------------------------------------------
-- Objetivo : distinguir a seleção de vendas da seleção de grupos de
--            vendedores.
--
-- Contexto : a empresa paga um bônus a quem cumpre as duas metas de março de
--            2026.
--
-- Entrada  : tabela vendas com vendedor, data, valor e situação.
--
-- Tarefa   : 1) Considere apenas vendas concluídas em março de 2026.
--            2) Prepare um relatório por vendedor usando WHERE, GROUP BY e
--               HAVING. Inclua quem fez pelo menos três vendas e faturou
--               R$ 2.000,00 ou mais no período.
--
-- Saída    : nome do vendedor, quantidade de vendas, faturamento e ticket
--            médio de cada pessoa elegível. O ticket médio é o valor médio
--            das vendas consideradas.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE vendas (
    codigo INTEGER PRIMARY KEY,
    vendedor TEXT,
    data_venda DATE,
    valor NUMERIC(10, 2),
    situacao TEXT
);

INSERT INTO vendas VALUES
    (1, 'Sasha', '2026-03-01', 500.00, 'Concluída'),
    (2, 'Reiner', '2026-03-02', 1200.00, 'Concluída'),
    (3, 'Mikasa', '2026-03-04', 650.00, 'Concluída'),
    (4, 'Jean', '2026-03-05', 850.00, 'Concluída'),
    (5, 'Sasha', '2026-03-09', 600.00, 'Concluída'),
    (6, 'Reiner', '2026-03-10', 1000.00, 'Concluída'),
    (7, 'Mikasa', '2026-03-11', 700.00, 'Concluída'),
    (8, 'Jean', '2026-03-12', 700.00, 'Concluída'),
    (9, 'Reiner', '2026-03-15', 400.00, 'Cancelada'),
    (10, 'Mikasa', '2026-03-18', 649.99, 'Concluída'),
    (11, 'Jean', '2026-03-21', 950.00, 'Concluída'),
    (12, 'Sasha', '2026-03-31', 900.00, 'Concluída'),
    (13, 'Mikasa', '2026-04-01', 300.00, 'Concluída'),
    (14, 'Jean', '2026-02-28', 1500.00, 'Concluída'),
    (15, 'Sasha', '2026-03-24', 125.00, 'Cancelada'),
    (16, 'Jean', '2026-03-27', 500.00, 'Concluída');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    vendedor,
    COUNT(*) AS quantidade_vendas,
    SUM(valor) AS faturamento,
    AVG(valor) AS ticket_medio
FROM vendas
WHERE situacao = 'Concluída'
    AND data_venda >= '2026-03-01'
    AND data_venda < '2026-04-01'
GROUP BY vendedor
HAVING COUNT(*) >= 3
    AND SUM(valor) >= 2000;