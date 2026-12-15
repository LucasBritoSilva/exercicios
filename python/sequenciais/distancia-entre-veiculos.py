# Tempo para dois carros atingirem uma distância
# ---------------------------------------------------------------------------
# Objetivo : o carro X anda a 60 km/h e o carro Y a 90 km/h, no mesmo sentido.
#            Calcular em quantos minutos a diferença entre eles atinge a
#            distância informada. Como a velocidade relativa é de 30 km/h,
#            cada quilômetro leva 2 minutos.
# Entrada  : a distância em km (inteiro).
# Saída    : o tempo seguido de " minutos".
# Exemplo  : Entrada:
#            30
#            Saída:
#            60 minutos

distancia = int(input())

minutos = distancia * 2

print(f"{minutos} minutos")
