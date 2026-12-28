-- Function — Chamada e exclusão
-- ---------------------------------------------------------------------------
-- Objetivo : chamar uma função com argumentos diferentes e identificar sua
--            assinatura para excluí-la.
--
-- Contexto : a papelaria de Trost quer simular um aumento nos preços do
--            material de cartografia antes de atualizar o catálogo.
--
-- Entrada  : o esquema treino_57_02 contém a tabela produtos e a função
--            aplicar_acrescimo. Ela recebe o preço e o percentual de aumento.
--
-- Tarefa   : 1) Chame a função com o preço literal de R$ 80,00 e um acréscimo
--               de 15%.
--            2) Em uma consulta, aplique a função aos preços da tabela com um
--               acréscimo de 10%. Mostre nome, preço original e preço
--               acrescido.
--            3) Exclua exclusivamente a função fornecida, indicando o esquema
--               e a assinatura correta.
--
-- Saída    : um valor na primeira chamada e uma linha por produto na
--            simulação. A tabela e os preços cadastrados devem permanecer
--            intactos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Use uma sessão própria em um banco de treino. Confira se treino_57_02
-- está livre. Se já existir, escolha outro nome em todo o exercício.
-- Execute a criação do esquema separadamente. Só prossiga se der certo.
-- Indique o esquema antes do nome de cada objeto desta atividade.

CREATE SCHEMA treino_57_02;

CREATE TABLE treino_57_02.produtos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    preco NUMERIC(10, 2)
);

INSERT INTO treino_57_02.produtos VALUES
    (1, 'Caderno de campo', 42.00),
    (2, 'Frasco de tinta', 10.50),
    (3, 'Pasta de mapas', 18.90),
    (4, 'Lápis de carvão', 7.00);

CREATE FUNCTION treino_57_02.aplicar_acrescimo(
    preco NUMERIC,
    percentual NUMERIC
)
RETURNS NUMERIC
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN preco * (1 + percentual / 100);
END;
$$;


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
