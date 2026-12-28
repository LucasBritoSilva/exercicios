-- Function com retorno tabular — Soldados por divisão
-- ---------------------------------------------------------------------------
-- Objetivo : retornar um conjunto de linhas e derivar o tipo de uma variável
--            local com %TYPE.
--
-- Contexto : a tesouraria quer conferir os soldos de uma divisão militar a
--            partir do código da divisão. Os valores são fictícios.
--
-- Entrada  : tabelas divisoes e soldados no esquema treino_57_03. Uma das
--            divisões ainda não tem soldados cadastrados.
--
-- Tarefa   : 1) Crie a função listar_soldados no esquema de treino. Ela
--               deve receber o código de uma divisão e retornar uma tabela
--               com nome, função e soldo dos soldados associados.
--            2) Use uma variável local cujo tipo venha de uma coluna
--               existente por meio de %TYPE. A variável deve participar da
--               seleção dos soldados.
--            3) Teste a função com as divisões 10, 20 e 30.
--
-- Saída    : uma linha por soldado da divisão informada. Para uma divisão
--            sem soldados, retorne uma tabela vazia com as mesmas colunas.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Use uma sessão própria em um banco de treino. Confira se treino_57_03
-- está livre. Se já existir, escolha outro nome em todo o exercício.
-- Execute a criação do esquema separadamente. Só prossiga se der certo.
-- Indique o esquema antes do nome de cada objeto desta atividade.

CREATE SCHEMA treino_57_03;

CREATE TABLE treino_57_03.divisoes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO treino_57_03.divisoes VALUES
    (10, 'Tropa de Exploração'),
    (20, 'Guarnição'),
    (30, 'Polícia Militar');

CREATE TABLE treino_57_03.soldados (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    funcao TEXT,
    soldo NUMERIC(10, 2),
    divisao_id INTEGER REFERENCES treino_57_03.divisoes(codigo)
);

INSERT INTO treino_57_03.soldados VALUES
    (1, 'Petra Ral', 'Soldado de elite', 4500.00, 10),
    (2, 'Hannes', 'Sentinela', 2800.00, 20),
    (3, 'Levi Ackerman', 'Capitão', 6300.00, 10),
    (4, 'Ian Dietrich', 'Líder de equipe', 4100.00, 20),
    (5, 'Oluo Bozado', 'Soldado de elite', 4800.00, 10);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
