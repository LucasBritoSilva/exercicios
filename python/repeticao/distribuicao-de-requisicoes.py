# Distribuição de requisições entre servidores
# ---------------------------------------------------------------------------
# Objetivo : distribuir as requisições de um balanceador de carga entre os
#            destinos A, B e C, em rodízio: a 1ª vai para A, a 2ª para B, a 3ª
#            para C e assim por diante.
# Entrada  : a quantidade total de requisições (inteiro).
# Saída    : a quantidade recebida por destino e a lista de requisições de cada
#            um.
# Exemplo  : Entrada:
#            8
#            Saída:
#            Destino A recebeu 3 requisições: [1, 4, 7]
#            Destino B recebeu 3 requisições: [2, 5, 8]
#            Destino C recebeu 2 requisições: [3, 6]

total = int(input("Quantas requisições o sistema vai receber? "))
lista_a = []
lista_b = []
lista_c = []

for requisicao in range(1, total + 1):
    if requisicao % 3 == 1:
        lista_a.append(requisicao)
    elif requisicao % 3 == 2:
        lista_b.append(requisicao)
    else:
        lista_c.append(requisicao)

print(f"Destino A recebeu {len(lista_a)} requisições: {lista_a}")
print(f"Destino B recebeu {len(lista_b)} requisições: {lista_b}")
print(f"Destino C recebeu {len(lista_c)} requisições: {lista_c}")
