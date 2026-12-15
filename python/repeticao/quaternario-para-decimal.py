# Conversão de quaternário para decimal sem usar string
# ---------------------------------------------------------------------------
# Objetivo : converter um número na base 4, lido como inteiro, para decimal.
#            Os dígitos são extraídos com % 10 e removidos com // 10, sem
#            nenhuma conversão do número para string.
# Entrada  : um número escrito em quaternário.
# Saída    : o valor correspondente em decimal.
# Exemplo  : Entrada:
#            132
#            Saída:
#            30

numero = int(input())

decimal = 0
potencia = 1  # 4 elevado à posição do dígito atual

while numero > 0:
    digito = numero % 10      # último dígito
    decimal += digito * potencia
    potencia *= 4
    numero //= 10             # remove o último dígito

print(decimal)
