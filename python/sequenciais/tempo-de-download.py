# Tempo de download
# ---------------------------------------------------------------------------
# Objetivo : calcular o tempo aproximado, em minutos, para baixar um arquivo. O
#            tamanho é dado em megabytes (MB) e a velocidade em megabits por
#            segundo (Mbps), sendo 1 MB igual a 8 Mb.
# Entrada  : o tamanho do arquivo em MB e a velocidade do link em Mbps (reais),
#            um por linha.
# Saída    : o tempo em minutos com 2 casas decimais.
# Exemplo  : Entrada:
#            750
#            100
#            Saída:
#            Tempo aproximado de download: 1.00 minutos

tamanho_mb = float(input("Tamanho do arquivo em MB: "))
velocidade_mbps = float(input("Velocidade do link em Mbps: "))

segundos = tamanho_mb * 8 / velocidade_mbps
minutos = segundos / 60

print(f"Tempo aproximado de download: {minutos:.2f} minutos")
