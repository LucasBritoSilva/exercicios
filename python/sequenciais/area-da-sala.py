# Área de uma sala
# ---------------------------------------------------------------------------
# Objetivo : calcular a área da sala de um apartamento a partir da largura e do
#            comprimento.
# Entrada  : a largura e o comprimento em metros (reais), um por linha.
# Saída    : a área em m² com 2 casas decimais.
# Exemplo  : Entrada:
#            3.5
#            4
#            Saída:
#            A área da sala é de 14.00 m²

largura = float(input("Informe a largura da sala: "))
comprimento = float(input("Informe o comprimento da sala: "))

area = largura * comprimento

print(f"A área da sala é de {area:.2f} m²")
