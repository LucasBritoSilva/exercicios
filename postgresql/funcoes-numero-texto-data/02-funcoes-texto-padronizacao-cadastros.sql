-- Funções de texto — Padronização de cadastros
-- ---------------------------------------------------------------------------
-- Objetivo : aplicar UPPER, LOWER, LENGTH e INITCAP em uma listagem.
--
-- Contexto : o atendimento precisa visualizar os contatos em um padrão
--            uniforme.
--
-- Entrada  : tabela contatos com nomes e e-mails escritos em diferentes
--            combinações de maiúsculas e minúsculas.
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
    (1, 'mArIa siLVa', 'MARIA@Loja.Example'),
    (2, 'BRUNO lima', 'Bruno.LIMA@REDE.example'),
    (3, 'ana CLARA reis', 'Ana.Reis@Loja.EXAMPLE'),
    (4, 'Vitor PAZ', 'vITOR@REDE.EXAMPLE'),
    (5, 'João leite', 'joao.Leite@Loja.example');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
