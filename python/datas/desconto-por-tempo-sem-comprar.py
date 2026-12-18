# Desconto pelo tempo sem comprar
# ---------------------------------------------------------------------------
# Objetivo : mostrar quantos dias se passaram desde a última compra do cliente
#            e oferecer um desconto quando forem mais de 30.
# Entrada  : a data da última compra no formato dd/mm/aaaa.
# Saída    : os dias passados e, se for o caso, a oferta de desconto. A
#            contagem usa a data atual, por isso o exemplo é ilustrativo.
# Exemplo  : Entrada:
#            10/01/2026
#            Saída (ilustrativa):
#            Passaram-se 342 dias desde a última compra
#            Temos um desconto especial para você voltar a comprar!

from datetime import date, datetime

texto = input("Data da última compra (dd/mm/aaaa): ")
ultima_compra = datetime.strptime(texto, "%d/%m/%Y").date()

dias = (date.today() - ultima_compra).days

print(f"Passaram-se {dias} dias desde a última compra")

if dias > 30:
    print("Temos um desconto especial para você voltar a comprar!")
