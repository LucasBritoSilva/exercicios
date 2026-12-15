# Consumo médio de um automóvel
# ---------------------------------------------------------------------------
# Objetivo : calcular quantos quilômetros o carro faz com um litro de
#            combustível.
# Entrada  : a distância percorrida em km (inteiro) e o combustível gasto em
#            litros (real), um valor por linha.
# Saída    : o consumo com 3 casas decimais seguido de " km/l".
# Exemplo  : Entrada:
#            500
#            35.0
#            Saída:
#            14.286 km/l

distancia = int(input())
combustivel = float(input())

consumo = distancia / combustivel

print(f"{consumo:.3f} km/l")
