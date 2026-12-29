-- AVG, MIN e MAX — Salários
-- ---------------------------------------------------------------------------
-- Objetivo : obter média e extremos de um conjunto de salários.
--
-- Contexto : o RH quer comparar a faixa salarial de um departamento com a da
--            empresa.
--
-- Entrada  : tabela funcionarios com departamento e salário mensal.
--
-- Tarefa   : 1) Apresente o salário médio, o menor e o maior salário da
--               empresa na mesma consulta.
--            2) Repita a análise apenas para o departamento de Logística.
--
-- Saída    : uma linha com os três indicadores em cada consulta. Use títulos
--            que identifiquem as medidas.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE funcionarios (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    departamento TEXT,
    salario NUMERIC(10, 2)
);

INSERT INTO funcionarios VALUES
    (1, 'Petra', 'Logística', 3200.00),
    (2, 'Rico', 'Compras', 4700.00),
    (3, 'Marco', 'Logística', 3850.00),
    (4, 'Kiyomi', 'Diretoria', 9200.00),
    (5, 'Moblit', 'Compras', 2800.00),
    (6, 'Mina', 'Logística', 5100.00),
    (7, 'Oluo', 'Logística', 3850.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT 
    AVG(salario) AS "Preço Médio",
    MIN(salario) AS "Menor Preço",
    MAX(salario) AS "Maior Preço"
FROM funcionarios;

SELECT 
    AVG(salario) AS "Preço Médio",
    MIN(salario) AS "Menor Preço",
    MAX(salario) AS "Maior Preço"
FROM funcionarios WHERE departamento = 'Logística';