# Conversão de metros para centímetros
# ---------------------------------------------------------------------------
# Objetivo : converter um comprimento em metros para centímetros.
# Entrada  : o comprimento em metros (real).
# Saída    : o comprimento em centímetros.
# Exemplo  : Entrada:
#            2.5
#            Saída:
#            2.5 m equivalem a 250.0 cm

metros = float(input("Informe o comprimento em metros: "))

centimetros = metros * 100

print(f"{metros} m equivalem a {centimetros} cm")
