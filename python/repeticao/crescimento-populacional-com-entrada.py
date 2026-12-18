# Crescimento populacional informado pelo usuário
# ---------------------------------------------------------------------------
# Objetivo : calcular em quantos anos a população A iguala ou ultrapassa a B,
#            com populações e taxas informadas e validadas (todas maiores que
#            zero), permitindo repetir a operação. Quando A é menor e não
#            cresce mais rápido que B, avisa que a ultrapassagem é impossível,
#            evitando repetição infinita.
# Entrada  : população A, população B (inteiros), taxa A e taxa B em
#            porcentagem (reais), um por linha, repetidos enquanto inválidos;
#            depois "s" para repetir ou outra resposta para encerrar.
# Saída    : a quantidade de anos ou o aviso de impossibilidade, a cada
#            operação.
# Exemplo  : Entrada:
#            80000
#            200000
#            3
#            1.5
#            s
#            1000
#            5000
#            1
#            2
#            n
#            Saída:
#            A população A iguala ou ultrapassa a B em 63 anos
#            A população A nunca alcançará a população B

repetir = "s"

while repetir == "s":
    populacao_a = int(input("População A: "))
    populacao_b = int(input("População B: "))

    while populacao_a <= 0 or populacao_b <= 0:
        print("As populações devem ser maiores que zero")
        populacao_a = int(input("População A: "))
        populacao_b = int(input("População B: "))

    taxa_a = float(input("Taxa de crescimento de A (%): "))
    taxa_b = float(input("Taxa de crescimento de B (%): "))

    while taxa_a <= 0 or taxa_b <= 0:
        print("As taxas devem ser maiores que zero")
        taxa_a = float(input("Taxa de crescimento de A (%): "))
        taxa_b = float(input("Taxa de crescimento de B (%): "))

    if populacao_a < populacao_b and taxa_a <= taxa_b:
        print("A população A nunca alcançará a população B")
    else:
        anos = 0

        while populacao_a < populacao_b:
            populacao_a *= 1 + taxa_a / 100
            populacao_b *= 1 + taxa_b / 100
            anos += 1

        print(f"A população A iguala ou ultrapassa a B em {anos} anos")

    repetir = input("Repetir a operação? (s para sim): ").strip().lower()
