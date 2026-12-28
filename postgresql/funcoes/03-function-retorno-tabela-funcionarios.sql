-- Function com retorno tabular — Funcionários
-- ---------------------------------------------------------------------------
-- Objetivo : retornar um conjunto de linhas e derivar o tipo de uma variável
--            local com %TYPE.
--
-- Contexto : o RH precisa consultar a equipe de um departamento pelo código.
--
-- Entrada  : tabelas departamentos e funcionarios no esquema treino_57_03. Um
--            dos departamentos ainda não tem funcionários.
--
-- Tarefa   : 1) Crie a função listar_funcionarios no esquema de treino. Ela
--               deve receber o código de um departamento e retornar uma
--               tabela com nome, cargo e salário dos funcionários associados.
--            2) Use uma variável local cujo tipo venha de uma coluna
--               existente por meio de %TYPE. A variável deve participar da
--               seleção dos funcionários.
--            3) Teste a função com os departamentos 10, 20 e 30.
--
-- Saída    : uma linha por funcionário do departamento informado. Para um
--            departamento sem funcionários, retorne uma tabela vazia com as
--            mesmas colunas.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Use uma sessão própria em um banco de treino. Confira se treino_57_03
-- está livre. Se já existir, escolha outro nome em todo o exercício.
-- Execute a criação do esquema separadamente. Só prossiga se der certo.
-- Indique o esquema antes do nome de cada objeto desta atividade.

CREATE SCHEMA treino_57_03;

CREATE TABLE treino_57_03.departamentos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO treino_57_03.departamentos VALUES
    (10, 'Projetos'),
    (20, 'Atendimento'),
    (30, 'Pesquisa');

CREATE TABLE treino_57_03.funcionarios (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    cargo TEXT,
    salario NUMERIC(10, 2),
    departamento_id INTEGER REFERENCES treino_57_03.departamentos(codigo)
);

INSERT INTO treino_57_03.funcionarios VALUES
    (1, 'Telma', 'Analista', 4500.00, 10),
    (2, 'Vítor', 'Atendente', 2800.00, 20),
    (3, 'Bianca', 'Coordenadora', 6300.00, 10),
    (4, 'Neto', 'Supervisor', 4100.00, 20),
    (5, 'Tânia', 'Analista', 4800.00, 10);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
