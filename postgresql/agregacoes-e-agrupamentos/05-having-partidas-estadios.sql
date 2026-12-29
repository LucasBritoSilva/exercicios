-- HAVING — Partidas por estádio
-- ---------------------------------------------------------------------------
-- Objetivo : filtrar grupos pela quantidade de registros.
--
-- Contexto : uma emissora vai destacar os estádios que receberam pelo menos
--            três jogos em uma série fictícia de amistosos internacionais
--            e clássicos locais.
--
-- Entrada  : tabela partidas com uma linha por jogo, com confronto e estádio.
--
-- Tarefa   : conte as partidas de cada estádio e use HAVING para manter
--            apenas os estádios que atendem ao critério da emissora.
--
-- Saída    : nome do estádio e quantidade de partidas, uma linha por estádio
--            selecionado.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE partidas (
    codigo INTEGER PRIMARY KEY,
    confronto TEXT,
    estadio TEXT
);

INSERT INTO partidas VALUES
    (1, 'Corinthians x Boca Juniors', 'Neo Química Arena'),
    (2, 'Flamengo x River Plate', 'Maracanã'),
    (3, 'Corinthians x Barcelona', 'Neo Química Arena'),
    (4, 'Boca Juniors x Palmeiras', 'La Bombonera'),
    (5, 'Fluminense x Porto', 'Maracanã'),
    (6, 'Corinthians x Milan', 'Neo Química Arena'),
    (7, 'Boca Juniors x Inter de Milão', 'La Bombonera'),
    (8, 'Flamengo x Liverpool', 'Maracanã'),
    (9, 'Barcelona x Ajax', 'Camp Nou'),
    (10, 'Corinthians x Palmeiras', 'Neo Química Arena');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT 
    estadio,
    COUNT(*)
FROM partidas
GROUP BY estadio
HAVING COUNT(*) >= 3;