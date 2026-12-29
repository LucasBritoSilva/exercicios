-- INNER JOIN e LEFT JOIN — Clubes e réplicas do Mundial
-- ---------------------------------------------------------------------------
-- Objetivo : comparar quais clubes aparecem em cada tipo de junção.
--
-- Contexto : um museu selecionou cinco clubes para uma exposição. Para cada
--            título que eles conquistaram no Mundial de Clubes da FIFA entre
--            2000 e 2015, a loja oferece uma réplica da taça. Os campeões
--            e os anos são históricos. O catálogo e os preços são fictícios.
--
-- Entrada  : tabelas clubes e replicas. Cada réplica pertence a um clube.
--            Os comentários indicam as edições da competição.
--
-- Tarefa   : 1) Use INNER JOIN para mostrar só os clubes com réplicas.
--            2) Use LEFT JOIN para mostrar todos os clubes, inclusive os
--               que não têm réplicas.
--
-- Saída    : dois relatórios com nome do clube, código da réplica e preço.
--            Preserve uma linha por réplica. No segundo relatório, deixe
--            os campos da réplica nulos para clubes sem correspondência.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clubes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO clubes VALUES
    (1, 'Corinthians'),
    (2, 'Palmeiras'),
    (3, 'Barcelona'),
    (4, 'Santos'),
    (5, 'São Paulo');

CREATE TEMP TABLE replicas (
    codigo INTEGER PRIMARY KEY,
    clube_id INTEGER REFERENCES clubes(codigo),
    preco NUMERIC(10, 2)
);

-- O palmeirense pediu um lugar na vitrine do Mundial.
-- O DBA ofereceu um LEFT JOIN.
INSERT INTO replicas VALUES
    (101, 3, 120.00), -- 2009
    (102, 1, 89.90),  -- 2000
    (103, 5, 300.00), -- 2005
    (104, 3, 210.00), -- 2011
    (105, 1, 49.90),  -- 2012
    (106, 3, 120.00); -- 2015


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT DISTINCT *
FROM clubes
INNER JOIN replicas
ON clubes.codigo = replicas.clube_id
ORDER BY clube_id

SELECT DISTINCT *
FROM clubes
LEFT JOIN replicas
ON clubes.codigo = replicas.clube_id
ORDER BY clube_id