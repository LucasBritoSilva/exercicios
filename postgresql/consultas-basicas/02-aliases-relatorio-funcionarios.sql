-- Aliases — Relatório de funcionários
-- ---------------------------------------------------------------------------
-- Objetivo : usar AS para dar nomes legíveis às colunas do resultado.
--
-- Contexto : o setor de pessoal precisa enviar uma listagem aos gestores.
--
-- Entrada  : tabela funcionarios com matrícula, nome, setor e data de
--            admissão.
--
-- Tarefa   : apresente as quatro colunas com os cabeçalhos “Matrícula”,
--            “Funcionário”, “Setor” e “Data de admissão”, nessa ordem.
--
-- Saída    : uma linha por funcionário. Os nomes originais das colunas devem
--            permanecer intactos na tabela.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE funcionarios (
    nr_mat INTEGER PRIMARY KEY,
    nm_func TEXT,
    ds_setor TEXT,
    dt_adm DATE
);

INSERT INTO funcionarios VALUES
    (301, 'Lia Paiva', 'Compras', '2023-04-10'),
    (302, 'André Melo', 'Logística', '2024-09-02'),
    (303, 'Raquel Dias', 'Compras', '2025-01-15'),
    (304, 'João Paz', 'Financeiro', '2025-07-03');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    nr_mat AS "Matrícula",
    nm_func AS "Funcionário",
    ds_setor AS "Setor",
    dt_adm AS "Data de admissão"
<<<<<<< HEAD
FROM funcionarios;
=======
FROM funcionarios;
>>>>>>> 942bee9 (adicionando exercicios)
