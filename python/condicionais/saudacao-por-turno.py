# Saudação por turno
# ---------------------------------------------------------------------------
# Objetivo : cumprimentar o estudante conforme o turno: M (matutino), V
#            (vespertino) ou N (noturno). Minúsculas também são aceitas.
# Entrada  : a letra do turno.
# Saída    : "Bom Dia!", "Boa Tarde!", "Boa Noite!" ou "Valor Inválido!".
# Exemplo  : Entrada:
#            V
#            Saída:
#            Boa Tarde!

turno = input("Em que turno você estuda? (M, V ou N): ").strip().upper()

if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa Noite!")
else:
    print("Valor Inválido!")
