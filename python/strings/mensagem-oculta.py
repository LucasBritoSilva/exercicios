# Mensagem oculta
# ---------------------------------------------------------------------------
# Objetivo : decodificar mensagens: pegar apenas as letras minúsculas, na ordem
#            em que aparecem, e inverter a sequência.
# Entrada  : a quantidade C e depois C mensagens, uma por linha.
# Saída    : uma mensagem decodificada por linha.
# Exemplo  : Entrada:
#            1
#            NoTApasCAL
#            Saída:
#            sapo

c = int(input())

for caso in range(c):
    mensagem = input()
    oculta = ""

    for letra in mensagem:
        if letra.islower():
            # Colocar cada letra na frente já produz a ordem invertida
            oculta = letra + oculta

    print(oculta)
