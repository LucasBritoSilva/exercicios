-- IN — Status de missões
-- ---------------------------------------------------------------------------
-- Objetivo : selecionar e excluir conjuntos de valores com IN e NOT IN.
--
-- Contexto : a Guarnição de Trost mantém uma lista de missões para o comando
--            e outra para a equipe que distribui suprimentos.
--
-- Entrada  : tabela missoes com cinco status possíveis.
--
-- Tarefa   : 1) Para o comando, liste as missões com status Planejada,
--               Autorizada ou Em curso.
--            2) Para a equipe de suprimentos, exclua da listagem as missões
--               com status Planejada, Concluída ou Cancelada.
--
-- Saída    : duas listas com código, responsável e status, sem alterar as
--            missões.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE missoes (
    codigo INTEGER PRIMARY KEY,
    responsavel TEXT,
    status TEXT
);

INSERT INTO missoes VALUES
    (201, 'Rico Brzenska', 'Planejada'),
    (202, 'Ian Dietrich', 'Autorizada'),
    (203, 'Hannes', 'Em curso'),
    (204, 'Mitabi Jarnach', 'Concluída'),
    (205, 'Dot Pixis', 'Cancelada'),
    (206, 'Anka Rheinberger', 'Autorizada'),
    (207, 'Kitz Woermann', 'Planejada'),
    (208, 'Rico Brzenska', 'Em curso');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM missoes
WHERE status IN ('Planejada', 'Autorizada', 'Em curso');

SELECT * FROM missoes
WHERE status NOT IN ('Planejada', 'Concluída', 'Cancelada');
