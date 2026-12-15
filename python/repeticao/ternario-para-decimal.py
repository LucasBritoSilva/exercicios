# Conversão de ternário para decimal sem usar string
# ---------------------------------------------------------------------------
# Objetivo : converter um número na base 3, lido como inteiro, para decimal.
#            Os dígitos são extraídos com % 10 e removidos com // 10, sem
#            nenhuma conversão do número para string.
# Entrada  : um número escrito em ternário.
# Saída    : o valor correspondente em decimal.
# Exemplo  : Entrada:
#            102
#            Saída:
#            11

numero = int(input())

decimal = 0
potencia = 1  # 3 elevado à posição do dígito atual

while numero > 0:
    digito = numero % 10      # último dígito
    decimal += digito * potencia
    potencia *= 3
    numero //= 10             # remove o último dígito

print(decimal)
