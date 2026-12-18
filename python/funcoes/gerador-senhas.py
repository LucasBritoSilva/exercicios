# Gerador de senhas
# ---------------------------------------------------------------------------
# Objetivo : gerar uma senha aleatória com pelo menos uma letra, um número e um
#            caractere especial, sem espaços. A função gerar_senha recebe o
#            comprimento e retorna a senha, ou None quando o comprimento é
#            menor que 4.
# Entrada  : o comprimento da senha; um valor menor que 4 ou que não seja
#            inteiro gera um erro e um novo pedido.
# Saída    : a senha gerada (aleatória; o exemplo é ilustrativo).
# Exemplo  : Entrada:
#            3
#            10
#            Saída (ilustrativa):
#            Comprimento inválido. Informe um número inteiro a partir de 4.
#            2^jgm'-@Uu

import random
import string


def gerar_senha(comprimento):
    if comprimento < 4:
        return None

    grupos = [string.ascii_letters, string.digits, string.punctuation]
    caracteres = []

    for grupo in grupos:
        caracteres.append(random.choice(grupo))

    todos = "".join(grupos)

    while len(caracteres) < comprimento:
        caracteres.append(random.choice(todos))

    random.shuffle(caracteres)
    return "".join(caracteres)


if __name__ == "__main__":
    senha = None

    while senha is None:
        try:
            senha = gerar_senha(int(input("Digite o comprimento da senha: ")))
        except ValueError:
            senha = None

        if senha is None:
            print("Comprimento inválido. Informe um número inteiro a partir de 4.")

    print(senha)
