-- Funções de data — Tempo de vínculo
-- ---------------------------------------------------------------------------
-- Objetivo : usar CURRENT_DATE, AGE e DATE_PART para trabalhar com datas e
--            anos completos.
--
-- Contexto : o RH quer atualizar o relatório de tempo de empresa e
--            identificar quem já completou cinco anos de vínculo.
--
-- Entrada  : tabela funcionarios com nome, data de nascimento e data de
--            admissão.
--
-- Tarefa   : 1) Apresente nome, data atual, idade em anos completos, ano e
--               mês da admissão e tempo de empresa em anos completos.
--            2) Repita o relatório apenas para quem já completou pelo menos
--               cinco anos na empresa na data de execução.
--
-- Saída    : considere se o aniversário e a data de admissão já passaram no
--            ano em curso. Use a data atual nas duas consultas.
--
-- Exemplo  : em 15/03/2026, Lívia tinha 30 anos e completava cinco anos de
--            empresa. Na mesma data, Jonas tinha quatro anos completos de
--            vínculo. A referência serve apenas para conferir a contagem.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE funcionarios (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    nascimento DATE,
    admissao DATE
);

INSERT INTO funcionarios VALUES
    (1, 'Lívia', '1995-09-18', '2021-03-15'),
    (2, 'Jonas', '1988-02-12', '2021-03-16'),
    (3, 'Dora', '1991-03-15', '2016-11-23'),
    (4, 'Murilo', '2001-11-28', '2025-01-02'),
    (5, 'Célia', '1998-08-04', '2023-07-01');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
