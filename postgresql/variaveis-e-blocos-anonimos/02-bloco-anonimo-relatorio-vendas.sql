-- Bloco anônimo — Relatório de vendas
-- ---------------------------------------------------------------------------
-- Objetivo : armazenar resultados de uma consulta em variáveis de PL/pgSQL.
--
-- Contexto : depois de um clássico entre Corinthians e Palmeiras, o caixa
--            da loja do estádio precisa fechar as vendas do dia.
--
-- Entrada  : tabela vendas com o valor e o status de cada venda.
--
-- Tarefa   : 1) Em um bloco anônimo, consulte os dados e guarde em variáveis
--               a quantidade de vendas concluídas, o faturamento total dessas
--               vendas e seu valor médio.
--            2) Apresente os três indicadores por meio de mensagens do
--               PostgreSQL.
--
-- Saída    : cada indicador deve aparecer com uma identificação clara. Vendas
--            pendentes e canceladas ficam fora dos três cálculos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino e a área de mensagens.
-- Execute a preparação e o bloco na mesma sessão.

CREATE TEMP TABLE vendas (
    codigo INTEGER PRIMARY KEY,
    valor NUMERIC(10, 2),
    status TEXT
);

INSERT INTO vendas VALUES
    (101, 180.00, 'Concluída'),
    (102, 900.00, 'Cancelada'),
    (103, 95.50, 'Concluída'),
    (104, 120.00, 'Pendente'),
    (105, 214.50, 'Concluída'),
    (106, 180.00, 'Concluída'),
    (107, 130.00, 'Concluída');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
