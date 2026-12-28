-- Procedure — Histórico de transferências
-- ---------------------------------------------------------------------------
-- Objetivo : integrar alterações de saldo e registro de movimentações sob
--            controle de transações.
--
-- Contexto : um simulador de futebol registra transferências entre as contas
--            dos clubes. Os saldos e as movimentações são fictícios e devem
--            permanecer consistentes.
--
-- Entrada  : tabelas contas e movimentacoes no esquema treino_58_03. O
--            histórico começa vazio. Considere contas existentes e distintas,
--            valores positivos e saldo suficiente.
--
-- Tarefa   : 1) Crie no esquema de treino a procedure transferir_valor com os
--               códigos de origem e destino e o valor. Ela deve debitar a
--               origem, creditar o destino e registrar uma movimentação com
--               os três dados.
--            2) Controle as transações fora da procedure. Em uma primeira
--               transação, chame-a para transferir R$ 250,00 da conta 11 para
--               a 22. Confirme e confira os saldos e o histórico.
--            3) Em outra transação, transfira R$ 120,00 da conta 22 para a 33
--               com a mesma procedure. Consulte os saldos e o histórico antes
--               de desfazer a operação com ROLLBACK.
--            4) Após o cancelamento, confira novamente as duas tabelas.
--
-- Saída    : apenas a primeira transferência deve permanecer no histórico. Os
--            saldos finais devem coincidir com os observados após a primeira
--            confirmação. Nenhum efeito da segunda transferência deve
--            persistir.
--
-- O Palmeiras já comemorava o crédito quando o VAR chamou o ROLLBACK.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Use uma sessão própria em um banco de treino. Confira se treino_58_03
-- está livre. Se já existir, escolha outro nome em todo o exercício.
-- Execute a criação do esquema separadamente. Só prossiga se der certo.
-- Indique o esquema antes do nome de cada objeto desta atividade.
-- Conclua a preparação e a criação da procedure antes das transferências.

CREATE SCHEMA treino_58_03;

CREATE TABLE treino_58_03.contas (
    codigo INTEGER PRIMARY KEY,
    titular TEXT,
    saldo NUMERIC(10, 2)
);

INSERT INTO treino_58_03.contas VALUES
    (11, 'Santos', 1200.00),
    (22, 'Corinthians', 480.00),
    (33, 'Palmeiras', 320.00);

CREATE TABLE treino_58_03.movimentacoes (
    origem_id INTEGER NOT NULL REFERENCES treino_58_03.contas(codigo),
    destino_id INTEGER NOT NULL REFERENCES treino_58_03.contas(codigo),
    valor NUMERIC(10, 2) NOT NULL
);


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
