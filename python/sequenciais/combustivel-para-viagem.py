# Combustível necessário para uma viagem
# ---------------------------------------------------------------------------
# Objetivo : calcular os litros gastos por um automóvel que faz 12 km/l.
# Entrada  : o tempo de viagem em horas (inteiro) e a velocidade média em km/h
#            (inteiro), um valor por linha.
# Saída    : a quantidade de litros com 3 casas decimais.
# Exemplo  : Entrada:
#            10
#            85
#            Saída:
#            70.833

tempo = int(input())
velocidade = int(input())

# distância = tempo * velocidade
litros = tempo * velocidade / 12

print(f"{litros:.3f}")
