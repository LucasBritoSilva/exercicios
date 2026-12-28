-- Transação — Transferência entre contas
-- ---------------------------------------------------------------------------
-- Objetivo : usar BEGIN, COMMIT e ROLLBACK para tratar dois lançamentos como
--            uma operação.
--
-- Contexto : a tesouraria de uma escola testa transferências entre duas
--            contas fictícias. A conta A é a do caixa geral e a B é a da
--            biblioteca.
--
-- Entrada  : tabela contas. A conta A começa com R$ 1.000,00 e a conta B com
--            R$ 500,00.
--
-- Tarefa   : 1) Inicie uma transação para transferir R$ 200,00 da conta A
--               para a B. Debite a origem, credite o destino, confirme a
--               operação e consulte os dois saldos.
--            2) Em outra transação, transfira R$ 100,00 da conta B para a A.
--               Confira os saldos provisórios, desfaça a operação com
--               ROLLBACK e consulte os saldos novamente.
--
-- Saída    : a primeira transferência deve permanecer após a confirmação. Ao
--            desfazer a segunda, os saldos devem voltar aos valores
--            observados após a primeira. O saldo conjunto deve ser
--            preservado.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Conclua a preparação antes de iniciar as transações na mesma sessão.

CREATE TEMP TABLE contas (
    codigo CHAR(1) PRIMARY KEY,
    saldo NUMERIC(10, 2)
);

INSERT INTO contas VALUES
    ('A', 1000.00),
    ('B', 500.00);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
