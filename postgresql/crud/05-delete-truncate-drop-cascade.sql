-- DELETE, TRUNCATE e DROP CASCADE
-- ---------------------------------------------------------------------------
-- Objetivo : distinguir a remoção de linhas, o esvaziamento de uma tabela e a
--            remoção de objetos dependentes.
--
-- Contexto : depois de testar a importação de artigos esportivos, a loja
--            vai limpar a fila de arquivos e desativar o catálogo de testes.
--
-- Entrada  : no esquema treino_53_05, as tabelas fila e catalogo são
--            descartáveis. A view vitrine depende de catalogo.
--
-- Tarefa   : 1) Use DELETE para remover da fila apenas os registros com
--               situação Processado.
--            2) Consulte a fila e confira os registros restantes.
--            3) Esvazie a fila com TRUNCATE.
--            4) Consulte a fila novamente e confira se as colunas continuam
--               disponíveis.
--            5) Use DROP TABLE com CASCADE apenas em catalogo.
--            6) Confira na lista de objetos o efeito sobre a view vitrine e
--               sobre a tabela fila.
--
-- Saída    : a primeira limpeza preserva os pendentes e os registros com
--            erro. Ao final, fila existe e está vazia. O catálogo e a view
--            dependente deixam de existir.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Use uma sessão própria em um banco de treino. Confira se treino_53_05
-- está livre. Se já existir, escolha outro nome em todo o exercício.
-- Execute a criação do esquema separadamente. Só prossiga se der certo.
-- Indique o esquema antes do nome de cada objeto desta atividade.

CREATE SCHEMA treino_53_05;

CREATE TABLE treino_53_05.fila (
    codigo INTEGER PRIMARY KEY,
    arquivo TEXT,
    situacao TEXT
);

INSERT INTO treino_53_05.fila VALUES
    (1, 'camisas.csv', 'Processado'),
    (2, 'chuteiras.csv', 'Pendente'),
    (3, 'meias.csv', 'Erro'),
    (4, 'bolas.csv', 'Processado'),
    (5, 'luvas.csv', 'Pendente');

CREATE TABLE treino_53_05.catalogo (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO treino_53_05.catalogo VALUES
    (10, 'Bola de campo'),
    (20, 'Bola de futsal');

CREATE VIEW treino_53_05.vitrine AS
SELECT codigo, nome
FROM treino_53_05.catalogo;


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
