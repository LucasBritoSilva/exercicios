-- IN — Status de pedidos
-- ---------------------------------------------------------------------------
-- Objetivo : selecionar e excluir conjuntos de valores com IN e NOT IN.
--
-- Contexto : o atendimento e a expedição precisam de listas diferentes.
--
-- Entrada  : tabela pedidos com cinco status possíveis.
--
-- Tarefa   : 1) Para o atendimento, liste os pedidos com status Pendente,
--               Pago ou Enviado.
--            2) Para a expedição, exclua da listagem os pedidos com status
--               Pendente, Entregue ou Cancelado.
--
-- Saída    : duas listas com código, cliente e status, sem alterar os
--            pedidos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE pedidos (
    codigo INTEGER PRIMARY KEY,
    cliente TEXT,
    status TEXT
);

INSERT INTO pedidos VALUES
    (201, 'Gabi', 'Pendente'),
    (202, 'Jorge', 'Pago'),
    (203, 'Kátia', 'Enviado'),
    (204, 'Léo', 'Entregue'),
    (205, 'Marta', 'Cancelado'),
    (206, 'Nina', 'Pago'),
    (207, 'Olavo', 'Pendente'),
    (208, 'Gabi', 'Enviado');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT * FROM pedidos WHERE status IN ('Pendente','Pago','Enviado');

SELECT * FROM pedidos WHERE status NOT IN ('Pendente','Entregue','Cancelado');