# Estado civil pela letra
# ---------------------------------------------------------------------------
# Objetivo : mostrar o estado civil correspondente à letra digitada: C
#            (Casado), S (Solteiro), D (Divorciado) ou V (Viúvo). Qualquer
#            outra letra é tratada como O (Outros). Minúsculas também são
#            aceitas.
# Entrada  : uma letra.
# Saída    : a letra seguida do estado civil.
# Exemplo  : Entrada:
#            c
#            Saída:
#            C - Casado

letra = input("Informe o estado civil (C, S, D, V ou O): ").strip().upper()

if letra == "C":
    print("C - Casado")
elif letra == "S":
    print("S - Solteiro")
elif letra == "D":
    print("D - Divorciado")
elif letra == "V":
    print("V - Viúvo")
else:
    print("O - Outros")
