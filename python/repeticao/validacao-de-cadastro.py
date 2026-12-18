# Validação de dados de um cadastro
# ---------------------------------------------------------------------------
# Objetivo : ler e validar cada informação, repetindo o pedido até ser aceita:
#            nome com mais de 3 caracteres, idade de 0 a 150, salário maior que
#            zero, sexo f ou m e estado civil s, c, v ou d.
# Entrada  : nome, idade (inteiro), salário (real), sexo e estado civil, nessa
#            ordem, um valor por linha, repetindo os rejeitados.
# Saída    : um aviso para cada valor rejeitado e a confirmação do cadastro.
# Exemplo  : Entrada:
#            Ana
#            Mariana
#            200
#            30
#            0
#            2500
#            x
#            f
#            c
#            Saída:
#            O nome deve ter mais de 3 caracteres
#            A idade deve estar entre 0 e 150
#            O salário deve ser maior que zero
#            O sexo deve ser f ou m
#            Cadastro concluído

nome = input("Nome: ")
while len(nome) <= 3:
    print("O nome deve ter mais de 3 caracteres")
    nome = input("Nome: ")

idade = int(input("Idade: "))
while idade < 0 or idade > 150:
    print("A idade deve estar entre 0 e 150")
    idade = int(input("Idade: "))

salario = float(input("Salário: "))
while salario <= 0:
    print("O salário deve ser maior que zero")
    salario = float(input("Salário: "))

sexo = input("Sexo (f ou m): ")
while sexo not in ["f", "m"]:
    print("O sexo deve ser f ou m")
    sexo = input("Sexo (f ou m): ")

estado_civil = input("Estado civil (s, c, v ou d): ")
while estado_civil not in ["s", "c", "v", "d"]:
    print("O estado civil deve ser s, c, v ou d")
    estado_civil = input("Estado civil (s, c, v ou d): ")

print("Cadastro concluído")
