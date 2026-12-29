-- JOIN, GROUP BY e ORDER BY — Classificação de clubes
-- ---------------------------------------------------------------------------
-- Objetivo : agrupar pontuações por clube e ordenar a classificação por dois
--            critérios.
--
-- Contexto : uma liga fictícia de futebol virtual atribui pontos aos clubes
--            pelo desempenho dos jogadores em cada rodada. Os clubes podem
--            entrar na disputa em rodadas diferentes.
--
-- Entrada  : tabelas clubes e pontuacoes. Cada registro de pontuacoes traz
--            os pontos de um clube em uma rodada, já calculados pelo jogo.
--
-- Tarefa   : 1) Monte a classificação dos clubes com pelo menos uma rodada
--               registrada. Mostre nome, quantidade de rodadas e total de
--               pontos.
--            2) Ordene do maior para o menor total de pontos. Em caso de
--               empate, use o nome do clube em ordem alfabética.
--
-- Saída    : uma linha por clube classificado, na ordem definida pela liga.
--            Não é necessário numerar as posições.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clubes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO clubes VALUES
    (1, 'Palmeiras'),
    (2, 'Corinthians'),
    (3, 'Flamengo'),
    (4, 'Santos'),
    (5, 'Boca Juniors'),
    (6, 'River Plate');

CREATE TEMP TABLE pontuacoes (
    codigo INTEGER PRIMARY KEY,
    clube_id INTEGER REFERENCES clubes(codigo),
    pontos NUMERIC(10, 2)
);

INSERT INTO pontuacoes VALUES
    (61, 1, 230.00),
    (62, 2, 350.00),
    (63, 3, 150.00),
    (64, 5, 180.00),
    (65, 1, 170.00),
    (66, 3, 100.00),
    (67, 2, 320.00),
    (68, 3, 150.00),
    (69, 6, 350.00);

-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    clubes.nome,
    COUNT(pontuacoes.codigo),
    SUM(pontuacoes.pontos)
FROM clubes
INNER JOIN pontuacoes
    ON clubes.codigo = pontuacoes.clube_id
GROUP BY clubes.codigo, clubes.nome;

SELECT
    clubes.nome,
    COUNT(pontuacoes.codigo),
    SUM(pontuacoes.pontos)
FROM clubes
INNER JOIN pontuacoes
    ON clubes.codigo = pontuacoes.clube_id
GROUP BY clubes.codigo, clubes.nome
ORDER BY SUM(pontuacoes.pontos) DESC, clubes.nome ASC;