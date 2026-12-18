# Lista de tarefas no terminal
# ---------------------------------------------------------------------------
# Objetivo : guardar as tarefas do dia, confirmando cada inclusão, até o
#            usuário apertar apenas Enter.
# Entrada  : uma tarefa por linha; uma linha vazia encerra.
# Saída    : a confirmação de cada tarefa, a quantidade e a lista completa.
# Exemplo  : Entrada:
#            Estudar Python
#            Lavar a louça
#
#            Saída:
#            Tarefa adicionada à lista de tarefas
#            Tarefa adicionada à lista de tarefas
#            Você tem 2 tarefas para hoje
#            ['Estudar Python', 'Lavar a louça']

tarefas = []

tarefa = input("Tarefa (Enter para encerrar): ").strip()

while tarefa != "":
    tarefas.append(tarefa)
    print("Tarefa adicionada à lista de tarefas")
    tarefa = input("Tarefa (Enter para encerrar): ").strip()

print(f"Você tem {len(tarefas)} tarefas para hoje")
print(tarefas)
