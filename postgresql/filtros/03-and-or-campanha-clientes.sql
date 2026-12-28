-- AND e OR — Campanha de clientes
-- ---------------------------------------------------------------------------
-- Objetivo : combinar alternativas com uma exigência obrigatória.
--
-- Contexto : uma loja vai enviar cupons de fidelidade e precisa evitar
--            convites indevidos.
--
-- Entrada  : tabela clientes com categoria, gasto acumulado e situação.
--
-- Tarefa   : selecione quem gastou pelo menos R$ 1.000,00 ou pertence à
--            categoria Premium. Em ambos os casos, o cliente precisa estar
--            ativo. Use AND e OR na mesma consulta.
--
-- Saída    : código e nome dos convidados. Nenhum cliente inativo pode
--            receber o cupom.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE clientes (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    categoria TEXT,
    gasto_acumulado NUMERIC(10, 2),
    situacao TEXT
);

INSERT INTO clientes VALUES
    (1, 'Mikasa', 'Comum', 1000.00, 'Ativo'),
    (2, 'Eren', 'Premium', 250.00, 'Ativo'),
    (3, 'Petra', 'Comum', 1250.00, 'Inativo'),
    (4, 'Marco', 'Premium', 490.00, 'Inativo'),
    (5, 'Frieda', 'Comum', 999.99, 'Ativo'),
    (6, 'Armin', 'Premium', 1850.00, 'Ativo'),
    (7, 'Hitch', 'Comum', 20.00, 'Inativo'),
    (8, 'Grisha', 'Premium', 2000.00, 'Inativo');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT codigo, nome FROM clientes
WHERE (gasto_acumulado >= 1000 OR categoria = 'Premium')
  AND situacao = 'Ativo';
