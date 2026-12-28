-- LIKE — Pesquisa de clientes
-- ---------------------------------------------------------------------------
-- Objetivo : usar os curingas de LIKE em pesquisas de texto.
--
-- Contexto : o suporte recebe informações parciais para localizar cadastros.
--
-- Entrada  : tabela clientes com código, nome e e-mail.
--
-- Tarefa   : 1) Localize os nomes que começam com Ana.
--            2) Localize os nomes que terminam com Silva.
--            3) Localize os e-mails que contêm o trecho @loja.example.
--            4) Localize os códigos formados por CL, exatamente um caractere
--               variável e o final 07.
--
-- Saída    : quatro listas independentes com código, nome e e-mail. Respeite
--            as maiúsculas e minúsculas indicadas.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo TEXT PRIMARY KEY,
    nome TEXT,
    email TEXT
);

INSERT INTO clientes VALUES
    ('CLA07', 'Ana Silva', 'ana@loja.example'),
    ('CLB07', 'Anabela Reis', 'bela@rede.example'),
    ('CLAB07', 'João Silva', 'joao@loja.example'),
    ('CL07', 'Mariana Silva Ramos', 'mari@rede.example'),
    ('CL908', 'Ana Luz', 'luz@outraloja.example'),
    ('CL307', 'Paulo Lima', 'paulo@rede.example'),
    ('XCLD07', 'Luana Silva', 'luana@loja.example'),
    ('CLP077', 'Rita Ana', 'rita@rede.example');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM clientes WHERE nome LIKE 'Ana%';

SELECT * FROM clientes WHERE nome LIKE '%Silva';

SELECT * FROM clientes WHERE email LIKE '%@loja.example%';

SELECT * FROM clientes WHERE codigo LIKE 'CL_07';