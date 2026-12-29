-- RIGHT JOIN e FULL JOIN — Conciliação de cadastros
-- ---------------------------------------------------------------------------
-- Objetivo : comparar cadastros que têm registros exclusivos em ambos os
--            lados.
--
-- Contexto : os depósitos de Trost e Shiganshina mantêm cadastros separados.
--            O mesmo equipamento pode ter descrições diferentes.
--
-- Entrada  : tabelas deposito_trost e deposito_shiganshina. O código
--            identifica o equipamento nos dois depósitos.
--
-- Tarefa   : 1) Mantenha deposito_trost à esquerda e deposito_shiganshina
--               à direita. Use RIGHT JOIN para conferir todos os itens de
--               Shiganshina.
--            2) Use FULL JOIN para incluir também os itens encontrados
--               apenas em Trost.
--
-- Saída    : código e descrição de cada depósito lado a lado, com cabeçalhos
--            distintos. Os campos sem correspondência devem ficar nulos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE deposito_trost (
    codigo TEXT PRIMARY KEY,
    descricao TEXT
);

INSERT INTO deposito_trost VALUES
    ('A10', 'Cabo de aço de 20 m'),
    ('A20', 'Cartucho de sinalização'),
    ('B10', 'Cantil de alumínio'),
    ('C30', 'Cilindro de gás'),
    ('D40', 'Estojo de lâminas');

CREATE TEMP TABLE deposito_shiganshina (
    codigo TEXT PRIMARY KEY,
    descricao TEXT
);

INSERT INTO deposito_shiganshina VALUES
    ('A10', 'Cabo de manobra 20 m'),
    ('B10', 'Cantil de alumínio'),
    ('B15', 'Cantil de couro'),
    ('C30', 'Reservatório de gás'),
    ('E50', 'Cartucho de sinalização');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    deposito_trost.codigo,
    deposito_trost.descricao,
    deposito_shiganshina.codigo,
    deposito_shiganshina.descricao
FROM deposito_trost
RIGHT JOIN deposito_shiganshina
    ON deposito_trost.codigo = deposito_shiganshina.codigo;

SELECT
    deposito_trost.codigo,
    deposito_trost.descricao,
    deposito_shiganshina.codigo,
    deposito_shiganshina.descricao
FROM deposito_trost
FULL JOIN deposito_shiganshina
    ON deposito_trost.codigo = deposito_shiganshina.codigo;