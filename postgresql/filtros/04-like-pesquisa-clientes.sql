-- LIKE — Pesquisa de clientes
-- ---------------------------------------------------------------------------
-- Objetivo : usar os curingas de LIKE em pesquisas de texto.
--
-- Contexto : o suporte da loja de Trost recebe pistas para localizar clientes.
--            Alguns cadastros antigos trazem o sobrenome antes do nome.
--
-- Entrada  : tabela clientes com código, nome e e-mail.
--
-- Tarefa   : 1) Localize os nomes que começam com Mi.
--            2) Localize os nomes que terminam com Ackerman.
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
    ('CLA07', 'Mikasa Ackerman', 'mikasa@loja.example'),
    ('CLB07', 'Miche Zacharius', 'miche@rede.example'),
    ('CLAB07', 'Levi Ackerman', 'levi@loja.example'),
    ('CL07', 'Ackerman, Kuchel', 'kuchel@rede.example'),
    ('CL908', 'Mitabi Jarnach', 'mitabi@outraloja.example'),
    ('CL307', 'Armin Arlert', 'armin@rede.example'),
    ('XCLD07', 'Kenny Ackerman', 'kenny@loja.example'),
    ('CLP077', 'Carolina, Mina', 'mina@rede.example');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM clientes WHERE nome LIKE 'Mi%';

SELECT * FROM clientes WHERE nome LIKE '%Ackerman';

SELECT * FROM clientes WHERE email LIKE '%@loja.example%';

SELECT * FROM clientes WHERE codigo LIKE 'CL_07';
