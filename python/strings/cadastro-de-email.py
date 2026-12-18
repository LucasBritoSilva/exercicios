# Cadastro de nome e e-mail
# ---------------------------------------------------------------------------
# Objetivo : cadastrar uma pessoa conferindo se os dois campos foram
#            preenchidos e se o e-mail tem "@" seguido, depois, de algum ponto.
# Entrada  : o nome e o e-mail, um por linha.
# Saída    : a confirmação do cadastro ou o motivo da recusa.
# Exemplo  : Entrada:
#            Lira
#            lira@gmail.com
#            Saída:
#            Cadastro realizado

nome = input("Nome: ").strip()
email = input("E-mail: ").strip()

posicao_arroba = email.find("@")

if not nome or not email:
    print("Preencha todos os dados corretamente")
elif posicao_arroba == -1 or email.find(".", posicao_arroba) == -1:
    print("E-mail inválido")
else:
    print("Cadastro realizado")
