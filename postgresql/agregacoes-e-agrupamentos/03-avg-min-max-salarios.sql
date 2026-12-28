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
    (1, 'Irene', 'Logística', 3200.00),
    (2, 'Olga', 'Compras', 4700.00),
    (3, 'Beto', 'Logística', 3850.00),
    (4, 'Soraia', 'Diretoria', 9200.00),
    (5, 'André', 'Compras', 2800.00),
    (6, 'Mel', 'Logística', 5100.00),
    (7, 'Silas', 'Logística', 3850.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
