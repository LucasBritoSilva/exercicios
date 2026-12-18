# Multa por excesso de peso na pesca
# ---------------------------------------------------------------------------
# Objetivo : calcular o excesso sobre o limite de 50 kg de peixes e a multa de
#            R$ 4.00 por quilo excedente.
# Entrada  : o peso dos peixes em kg (real).
# Saída    : o excesso e a multa, ou o aviso de que não há multa.
# Exemplo  : Entrada:
#            57.5
#            Saída:
#            Excesso: 7.50 kg
#            Multa: R$ 30.00

peso = float(input("Peso dos peixes em kg: "))

if peso > 50:
    excesso = peso - 50
    multa = excesso * 4
    print(f"Excesso: {excesso:.2f} kg")
    print(f"Multa: R$ {multa:.2f}")
else:
    print("Peso dentro do limite. Não há multa.")
