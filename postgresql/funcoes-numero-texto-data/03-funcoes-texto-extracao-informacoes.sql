-- Funções de texto — Extração de informações
-- ---------------------------------------------------------------------------
-- Objetivo : localizar, extrair e substituir trechos com STRPOS, SUBSTRING e
--            REPLACE.
--
-- Contexto : uma equipe precisa identificar lotes de produtos e os contatos
--            dos fornecedores.
--
-- Entrada  : tabela lotes com códigos no formato de três letras, ano e
--            sequência, separados por hífens. Os e-mails têm usuários de
--            tamanhos variados.
--
-- Tarefa   : 1) Extraia o prefixo de três letras e o ano de cada código.
--            2) Informe a posição do caractere @ no e-mail.
--            3) Extraia a parte do e-mail anterior ao @.
--            4) Mostre uma versão do código com barras no lugar dos hífens.
--
-- Saída    : uma consulta com o código e o e-mail originais e os cinco campos
--            obtidos. Preserve os dados da tabela.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE lotes (
    codigo TEXT PRIMARY KEY,
    email TEXT
);

INSERT INTO lotes VALUES
    ('TEC-2026-001', 'ti@oficina.example'),
    ('MOV-2025-018', 'compras.moveis@loja.example'),
    ('PAP-2024-107', 'ian7@papel.example'),
    ('ILU-2026-042', 'contato@sul.example'),
    ('TEC-2025-222', 'x@lote.example');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
