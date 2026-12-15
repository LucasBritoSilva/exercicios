# Cifra de Paulo
# ---------------------------------------------------------------------------
# Objetivo : criptografar uma mensagem avançando cada letra 4 posições no
#            alfabeto. Os espaços são preservados, e as letras presentes na
#            palavra-chave não mudam.
# Entrada  : a palavra-chave na primeira linha e a mensagem na segunda (letras
#            minúsculas e espaços).
# Saída    : a mensagem criptografada.
# Exemplo  : Entrada:
#            amo
#            programacao
#            Saída:
#            tvokvamagao

DESLOCAMENTO = 4

chave = input()
mensagem = input()
cifrada = ""

for caractere in mensagem:
    if caractere == " " or caractere in chave:
        cifrada += caractere
    else:
        posicao = ord(caractere) - ord("a")
        nova_posicao = (posicao + DESLOCAMENTO) % 26  # depois de z volta ao a
        cifrada += chr(ord("a") + nova_posicao)

print(cifrada)
