# Atendimentos de uma clínica veterinária
# ---------------------------------------------------------------------------
# Objetivo : contar os atendimentos do dia por tipo de animal. Códigos fora de
#            1 a 5 são ignorados.
# Entrada  : um código por linha: 1 = cachorro, 2 = gato, 3 = roedor,
#            4 = outros, 5 = encerrar. O código 3 aparece como "Coelho" no
#            relatório, como nos exemplos do enunciado.
# Saída    : o relatório com o total e a quantidade de cada tipo.
# Exemplo  : Entrada:
#            1
#            2
#            5
#            Saída:
#            ATENDIMENTOS DO DIA
#            Atendimentos totais: 2
#            Cachorro: 1
#            Gato: 1
#            Coelho: 0
#            Outros: 0


def mostrar_relatorio(cachorros, gatos, coelhos, outros):
    total = cachorros + gatos + coelhos + outros

    print("ATENDIMENTOS DO DIA")
    print(f"Atendimentos totais: {total}")
    print(f"Cachorro: {cachorros}")
    print(f"Gato: {gatos}")
    print(f"Coelho: {coelhos}")
    print(f"Outros: {outros}")


cachorros = 0
gatos = 0
coelhos = 0
outros = 0

codigo = int(input())

while codigo != 5:
    if codigo == 1:
        cachorros += 1
    elif codigo == 2:
        gatos += 1
    elif codigo == 3:
        coelhos += 1
    elif codigo == 4:
        outros += 1

    codigo = int(input())

mostrar_relatorio(cachorros, gatos, coelhos, outros)
