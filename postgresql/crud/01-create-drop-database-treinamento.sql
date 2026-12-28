-- CREATE e DROP DATABASE — Banco de treinamento
-- ---------------------------------------------------------------------------
-- Objetivo : criar, verificar e excluir um banco descartável.
--
-- Contexto : a equipe de TI de uma escola precisa testar a criação e a
--            exclusão de um banco em uma instalação local de treinamento
--            antes de preparar o laboratório para a próxima turma.
--
-- Entrada  : uma conexão com permissão de criação de bancos e um nome livre,
--            por exemplo treino_crud_53_01.
--
-- Tarefa   : 1) Confira a lista de bancos. Se o nome já existir, escolha um
--               nome inédito e mantenha-o em toda a atividade.
--            2) Crie o banco e atualize a lista para verificar sua
--               existência.
--            3) Conecte-se ao banco criado e confirme o nome da conexão.
--            4) Feche as conexões de teste com ele e conecte-se a outro banco
--               da mesma instância.
--            5) Exclua somente o banco que acabou de criar. Confira novamente
--               a lista de bancos.
--
-- Saída    : o banco de teste aparece após a criação e desaparece ao final.
--            Todos os bancos preexistentes permanecem intactos.
-- ---------------------------------------------------------------------------


-- PREPARAÇÃO DO AMBIENTE
-- Use apenas uma instância de treino. Comece em outro banco, como postgres.
-- Execute a criação e a exclusão separadamente, fora de transações,
-- com confirmação automática ativada. Se a criação falhar, pare.


-- RESOLUÇÃO
-- Escreva sua solução abaixo.
