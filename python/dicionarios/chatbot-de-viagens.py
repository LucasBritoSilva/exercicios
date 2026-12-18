# Chatbot de recomendações de viagens
# ---------------------------------------------------------------------------
# Objetivo : dizer se o destino é bom no mês escolhido. Se não for, listar os
#            bons destinos do mês e indicar quando ir ao local desejado. Como o
#            enunciado não define um critério de melhor mês, indica o primeiro
#            do ano em que o local aparece.
# Entrada  : o mês (jan a dez) e o destino, um por linha.
# Saída    : a recomendação.
# Exemplo  : Entrada:
#            mar
#            japão
#            Saída:
#            Bons destinos em mar: Brasil, Marrocos, EUA, Egito, Dubai
#            O melhor mês para Japão é out

viagens_mensais = {
    'jan': ['Tailândia', 'Brasil', 'Antártica', 'África do Sul', 'Argentina'],
    'fev': ['Tailândia', 'Brasil', 'Argentina', 'Uruguai', 'África do Sul'],
    'mar': ['Brasil', 'Marrocos', 'EUA', 'Egito', 'Dubai'],
    'abr': ['Brasil', 'Marrocos', 'Egito', 'Dubai', 'Equador'],
    'mai': ['Brasil', 'EUA', 'Itália', 'França', 'Inglaterra'],
    'jun': ['Brasil', 'Itália', 'França', 'Grécia', 'Turquia'],
    'jul': ['Brasil', 'Itália', 'França', 'Grécia', 'Turquia'],
    'ago': ['Brasil', 'Itália', 'França', 'Grécia', 'Turquia'],
    'set': ['Brasil', 'Croácia', 'Grécia', 'México', 'Alemanha'],
    'out': ['Brasil', 'Alemanha', 'Japão', 'Chile', 'Indonésia'],
    'nov': ['Brasil', 'México', 'Costa Rica', 'Barbados', 'Colômbia'],
    'dez': ['Tailândia', 'México', 'Costa Rica', 'Barbados', 'Colômbia'],
}

mes = input("Mês da viagem (jan a dez): ").strip().lower()

if mes not in viagens_mensais:
    print("Mês inválido")
else:
    destino = input("Para onde deseja viajar? ").strip().lower()
    nomes_do_mes = [lugar.lower() for lugar in viagens_mensais[mes]]

    if destino in nomes_do_mes:
        print("É um ótimo lugar para viajar nesse mês")
    else:
        print(f"Bons destinos em {mes}: {', '.join(viagens_mensais[mes])}")

        melhor_mes = ""

        for outro_mes, lugares in viagens_mensais.items():
            for lugar in lugares:
                if lugar.lower() == destino and melhor_mes == "":
                    melhor_mes = outro_mes
                    nome_destino = lugar

        if melhor_mes:
            print(f"O melhor mês para {nome_destino} é {melhor_mes}")
        else:
            print("Esse destino não aparece em nenhum mês")
