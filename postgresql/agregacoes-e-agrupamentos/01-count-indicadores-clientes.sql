-- COUNT — Indicadores de clientes
-- ---------------------------------------------------------------------------
-- Objetivo : contar linhas, valores preenchidos e valores distintos.
--
-- Contexto : a equipe de atendimento precisa avaliar a cobertura do cadastro.
--
-- Entrada  : tabela clientes. Telefones ausentes estão registrados como NULL.
--
-- Tarefa   : use COUNT em quatro consultas independentes.
--            1) Conte todos os clientes.
--            2) Conte apenas os clientes ativos.
--            3) Conte os clientes com telefone cadastrado.
--            4) Conte as cidades distintas.
--
-- Saída    : quatro contagens identificadas. Clientes que compartilham um
--            telefone contam individualmente no terceiro indicador.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    situacao TEXT,
    telefone TEXT,
    cidade TEXT
);

INSERT INTO clientes VALUES
    (1, 'Joana', 'Ativo', '0000-0101', 'Cuiabá'),
    (2, 'Mauro', 'Inativo', NULL, 'Sinop'),
    (3, 'Lila', 'Ativo', '0000-0103', 'Cuiabá'),
    (4, 'Enzo', 'Ativo', NULL, 'Várzea Grande'),
    (5, 'Nara', 'Inativo', '0000-0105', 'Rondonópolis'),
    (6, 'Tiago', 'Ativo', '0000-0101', 'Sinop'),
    (7, 'Diana', 'Inativo', '0000-0107', 'Cuiabá'),
    (8, 'Ari', 'Ativo', '0000-0108', 'Sinop');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
