-- JOIN — Matrículas de estudantes
-- ---------------------------------------------------------------------------
-- Objetivo : relacionar três tabelas e aplicar um filtro ao relatório.
--
-- Contexto : a secretaria precisa da lista geral de matrículas e de uma lista
--            para a coordenação de um curso.
--
-- Entrada  : tabelas alunos, cursos e matriculas. Um aluno pode frequentar
--            mais de um curso.
--
-- Tarefa   : 1) Mostre todas as matrículas com nome do aluno, nome do curso,
--               data da matrícula e situação.
--            2) Gere o mesmo relatório somente para o curso de Fotografia.
--
-- Saída    : uma linha por matrícula, em qualquer situação. Alunos sem
--            matrícula ficam fora dos dois relatórios.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Abra uma sessão própria em um banco de treino.
-- Execute a preparação e a resolução na mesma sessão.

CREATE TEMP TABLE alunos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO alunos VALUES
    (1, 'Mikasa Ackerman'),
    (2, 'Armin Arlert'),
    (3, 'Annie Leonhart'),
    (4, 'Jean Kirstein'),
    (5, 'Historia Reiss');

CREATE TEMP TABLE cursos (
    codigo INTEGER PRIMARY KEY,
    nome TEXT
);

INSERT INTO cursos VALUES
    (11, 'Fotografia'),
    (12, 'Ilustração'),
    (13, 'Edição de vídeo');

CREATE TEMP TABLE matriculas (
    codigo INTEGER PRIMARY KEY,
    aluno_id INTEGER REFERENCES alunos(codigo),
    curso_id INTEGER REFERENCES cursos(codigo),
    data_matricula DATE,
    situacao TEXT
);

INSERT INTO matriculas VALUES
    (101, 1, 11, '2026-02-01', 'Ativa'),
    (102, 1, 13, '2026-02-03', 'Ativa'),
    (103, 3, 12, '2026-02-03', 'Trancada'),
    (104, 2, 11, '2026-02-05', 'Cancelada'),
    (105, 4, 11, '2026-02-08', 'Ativa'),
    (106, 4, 12, '2026-02-09', 'Ativa');


-- RESOLUÇÃO
-- Escreva sua solução abaixo.

SELECT
    alunos.nome,
    cursos.nome,
    matriculas.data_matricula,
    matriculas.situacao
FROM matriculas
INNER JOIN alunos
    ON matriculas.aluno_id = alunos.codigo
INNER JOIN cursos
    ON matriculas.curso_id = cursos.codigo

SELECT
    alunos.nome,
    cursos.nome,
    matriculas.data_matricula,
    matriculas.situacao
FROM matriculas
INNER JOIN alunos
    ON matriculas.aluno_id = alunos.codigo
INNER JOIN cursos
    ON matriculas.curso_id = cursos.codigo
WHERE cursos.nome = 'Fotografia';