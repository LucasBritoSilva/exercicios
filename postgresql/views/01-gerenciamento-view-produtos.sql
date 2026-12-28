-- Gerenciamento de view de produtos
-- ---------------------------------------------------------------------------
-- Objetivo : praticar CREATE VIEW, CREATE OR REPLACE VIEW, ALTER VIEW e DROP
--            VIEW.
--
-- Contexto : a vitrine da loja deve passar a exibir apenas produtos ativos
--            disponíveis para venda.
--
-- Entrada  : tabela temporária produtos com nome, categoria, preço, estoque e
--            situação.
--
-- Tarefa   : 1) Crie a view temporária produtos_ativos com as cinco colunas
--               dos produtos ativos, na ordem da tabela.
--            2) Consulte a view e confira se há produtos sem estoque.
--            3) Substitua a definição para exigir também estoque positivo.
--               Preserve nomes, tipos e ordem das colunas existentes.
--            4) Renomeie a view para produtos_disponiveis com ALTER VIEW.
--            5) Consulte a view pelo novo nome e compare os resultados.
--            6) Exclua apenas a view criada neste exercício.
--            7) Confira os dados e a estrutura da tabela produtos.
--
-- Saída    : a segunda listagem deve retirar os ativos sem estoque e
--            continuar excluindo os inativos. Ao final, a tabela deve
--            conservar as cinco colunas e os seis registros originais.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE produtos (
    nome TEXT,
    categoria TEXT,
    preco NUMERIC(10, 2),
    estoque INTEGER,
    situacao TEXT
);

INSERT INTO produtos VALUES
    ('Chaleira', 'Cozinha', 149.90, 5, 'Ativo'),
    ('Frigideira', 'Cozinha', 115.00, 0, 'Ativo'),
    ('Jarra', 'Cozinha', 39.90, 4, 'Inativo'),
    ('Vaso', 'Decoração', 65.00, 2, 'Ativo'),
    ('Moldura', 'Decoração', 24.00, 0, 'Inativo'),
    ('Relógio', 'Decoração', 89.90, 0, 'Ativo');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
