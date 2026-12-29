-- GROUP BY — Desempenho de jogadores
-- ---------------------------------------------------------------------------
-- Objetivo : combinar GROUP BY com várias funções de agregação.
--
-- Contexto : em um torneio de exibição fictício, Tite e Pep Guardiola
--            querem comparar as distâncias que os jogadores percorreram
--            em alta velocidade.
--
-- Entrada  : tabela atuacoes com um registro por atuação. Cada código
--            identifica a participação de um jogador em uma partida.
--            A coluna distancia_m registra a distância em metros.
--
-- Tarefa   : agrupe as atuações por jogador. Informe o nome, o número de
--            partidas disputadas, a distância total, a distância média por
--            partida e a maior distância em uma única partida.
--
-- Saída    : uma linha por jogador. Considere todas as atuações, mesmo
--            quando um jogador percorreu a mesma distância em dois jogos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE atuacoes (
    codigo INTEGER PRIMARY KEY,
    jogador TEXT,
    distancia_m NUMERIC(10, 2)
);

INSERT INTO atuacoes VALUES
    (101, 'Paulinho', 420.00),
    (102, 'Renato Augusto', 230.50),
    (103, 'Lionel Messi', 930.00),
    (104, 'Paulinho', 420.00),
    (105, 'Renato Augusto', 789.50),
    (106, 'Romarinho', 150.00),
    (107, 'Paulinho', 180.00),
    (108, 'Lionel Messi', 270.00),
    (109, 'Renato Augusto', 330.00),
    (110, 'Renato Augusto', 450.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    jogador,
    COUNT(*) AS partidas,
    SUM(distancia_m) AS distancia_total,
    AVG(distancia_m) AS distancia_media,
    MAX(distancia_m) AS maior_distancia
FROM atuacoes
GROUP BY jogador;