# Tempo para criar a lista de um sorteio
# ---------------------------------------------------------------------------
# Objetivo : medir quanto tempo leva para criar uma lista com um número para
#            cada um dos 100 milhões de funcionários. Atenção: a execução
#            completa precisa de alguns GB de memória livre; reduza
#            quantidade_funcionarios para testar.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o tempo gasto em segundos (o exemplo é ilustrativo, medido com
#            100000 funcionários).
# Exemplo  : Saída (ilustrativa):
#            Demorou 0.006 segundos para rodar o código

import time

tempo_inicial = time.time()

sorteio_funcionarios = []
quantidade_funcionarios = 100000000

for numero in range(quantidade_funcionarios):
    sorteio_funcionarios.append(numero)

tempo_final = time.time()

print(f"Demorou {tempo_final - tempo_inicial:.3f} segundos para rodar o código")
