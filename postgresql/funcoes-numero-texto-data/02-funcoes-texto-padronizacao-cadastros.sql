-- Funções de texto — Padronização de cadastros
-- ---------------------------------------------------------------------------
-- Objetivo : aplicar UPPER, LOWER, LENGTH e INITCAP em uma listagem.
--
-- Contexto : o atendimento precisa visualizar os contatos em um padrão
--            uniforme.
--
-- Entrada  : tabela contatos com nomes e e-mails em diferentes combinações
--            de maiúsculas e minúsculas. Um nome inclui um apelido entre
--            parênteses. Considere o campo inteiro.
--
-- Tarefa   : mostre o nome em maiúsculas, o e-mail em minúsculas, o nome com
--            a inicial de cada palavra em maiúscula e a quantidade de
--            caracteres do nome original, incluindo espaços.
--
-- Saída    : uma linha por contato. Faça as transformações somente no
--            resultado da consulta e preserve o cadastro original.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE contatos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    email TEXT
);

INSERT INTO contatos VALUES
    (1, 'mIkAsA acKerMan', 'MIKASA@Loja.Example'),
    (2, 'LEVI ackerman', 'Levi.ACKERMAN@REDE.example'),
    (3, 'historia REISS (krista)', 'Historia.Reiss@Loja.EXAMPLE'),
    (4, 'Armin ARLERT', 'aRMIN@REDE.EXAMPLE'),
    (5, 'Hange zoë', 'hange.Zoe@Loja.example');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
