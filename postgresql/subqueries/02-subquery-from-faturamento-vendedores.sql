-- Subquery FROM — Faturamento de vendedores
-- ---------------------------------------------------------------------------
-- Objetivo : calcular uma média sobre resultados agrupados com uma subquery
--            no FROM.
--
-- Contexto : a gerência quer conhecer o faturamento médio por vendedor no
--            mês, dando o mesmo peso a cada pessoa.
--
-- Entrada  : tabela vendas com várias operações por vendedor e quantidades
--            diferentes de vendas.
--
-- Tarefa   : 1) Obtenha a média dos faturamentos totais dos vendedores com
--               uma subquery no FROM.
--            2) Em uma consulta separada, obtenha a média dos valores das
--               vendas individuais para comparação.
--
-- Saída    : duas médias identificadas. Na primeira, cada vendedor contribui
--            uma vez. Na segunda, cada venda contribui uma vez.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE vendas (
    codigo INTEGER PRIMARY KEY,
    vendedor TEXT,
    valor NUMERIC(10, 2)
);

INSERT INTO vendas VALUES
    (1, 'Luan', 200.00),
    (2, 'Marta', 150.00),
    (3, 'Rebeca', 400.00),
    (4, 'Luan', 550.00),
    (5, 'Rebeca', 250.00),
    (6, 'Marta', 300.00),
    (7, 'Rebeca', 500.00),
    (8, 'Marta', 150.00),
    (9, 'Rebeca', 200.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
