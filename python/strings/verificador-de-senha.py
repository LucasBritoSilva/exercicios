# Verificador de senha
# ---------------------------------------------------------------------------
# Objetivo : validar uma senha: precisa ser igual à confirmação, ter mais de 8
#            caracteres e conter letras e números.
# Entrada  : a senha e a confirmação, uma por linha.
# Saída    : senha válida ou o motivo da recusa.
# Exemplo  : Entrada:
#            python2026
#            python2026
#            Saída:
#            Senha válida

senha = input("Senha: ")
confirmacao = input("Confirme a senha: ")

tem_letra = False
tem_numero = False

for caractere in senha:
    if caractere.isalpha():
        tem_letra = True
    if caractere.isdigit():
        tem_numero = True

if senha != confirmacao:
    print("A senha e a confirmação são diferentes")
elif len(senha) <= 8:
    print("A senha deve ter mais de 8 caracteres")
elif not tem_letra or not tem_numero:
    print("A senha deve ter letras e números")
else:
    print("Senha válida")
