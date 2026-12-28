-- WHERE — Divisões militares
-- ---------------------------------------------------------------------------
-- Objetivo : comparar valores de texto com WHERE.
--
-- Contexto : o comando de Trost precisa de duas listas de soldados para
--            planejar a defesa do distrito.
--
-- Entrada  : tabela soldados com código, nome e divisão militar.
--
-- Tarefa   : 1) Liste os soldados da Tropa de Exploração.
--            2) Em outra consulta, liste os soldados que não pertencem à
--               Polícia Militar.
--
-- Saída    : código, nome e divisão de cada soldado selecionado em cada
--            lista.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE soldados (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    divisao TEXT
);

INSERT INTO soldados VALUES
    (11, 'Levi Ackerman', 'Tropa de Exploração'),
    (12, 'Annie Leonhart', 'Polícia Militar'),
    (13, 'Hannes', 'Guarnição'),
    (14, 'Hange Zoë', 'Tropa de Exploração'),
    (15, 'Hitch Dreyse', 'Polícia Militar'),
    (16, 'Rico Brzenska', 'Guarnição'),
    (17, 'Erwin Smith', 'Tropa de Exploração');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM soldados WHERE divisao = 'Tropa de Exploração';

SELECT * FROM soldados WHERE divisao != 'Polícia Militar';
