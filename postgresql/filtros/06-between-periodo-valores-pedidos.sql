-- BETWEEN — Período e valores de pedidos
-- ---------------------------------------------------------------------------
-- Objetivo : combinar dois intervalos inclusivos com BETWEEN.
--
-- Contexto : uma livraria vai auditar os pedidos de março que ficaram dentro
--            de uma faixa de valores.
--
-- Entrada  : tabela pedidos com código, cliente, valor e data.
--
-- Tarefa   : liste os pedidos de março de 2026 com valor entre R$ 100,00
--            e R$ 500,00. Inclua os extremos das duas faixas.
--
-- Saída    : todos os campos dos pedidos que atendem aos dois critérios ao
--            mesmo tempo.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    cliente TEXT,
    valor NUMERIC(10, 2),
    data_pedido DATE
);

INSERT INTO pedidos VALUES
    (301, 'Pieck', 100.00, '2026-03-01'),
    (302, 'Porco Galliard', 500.00, '2026-03-31'),
    (303, 'Yelena', 235.90, '2026-03-14'),
    (304, 'Falco', 280.00, '2026-02-28'),
    (305, 'Sasha', 310.00, '2026-04-01'),
    (306, 'Jean', 99.99, '2026-03-20'),
    (307, 'Mikasa', 500.01, '2026-03-05'),
    (308, 'Historia', 500.00, '2026-03-12'),
    (309, 'Reiner', 100.00, '2026-03-18'),
    (310, 'Annie', 365.00, '2026-03-31'),
    (311, 'Connie', 289.00, '2026-03-01');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM pedidos
WHERE valor BETWEEN 100 AND 500
  AND data_pedido BETWEEN '2026-03-01' AND '2026-03-31';
