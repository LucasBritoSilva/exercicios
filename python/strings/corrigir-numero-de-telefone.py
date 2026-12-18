# Validação e correção de número de telefone
# ---------------------------------------------------------------------------
# Objetivo : ler um telefone, com ou sem traço, e acrescentar o dígito 3 na
#            frente quando ele tiver apenas 7 dígitos.
# Entrada  : o número do telefone.
# Saída    : o número corrigido sem e com formatação, ou o aviso de que não há
#            correção a fazer.
# Exemplo  : Entrada:
#            461-0133
#            Saída (resumo):
#            Valida e corrige número de telefone
#            Telefone possui 7 dígitos. Vou acrescentar o dígito três na fr ...
#            Telefone corrigido sem formatação: 34610133
#            Telefone corrigido com formatação: 3461-0133

print("Valida e corrige número de telefone")

telefone = input("Telefone: ").replace("-", "")

if len(telefone) == 7 and telefone.isdigit():
    print("Telefone possui 7 dígitos. Vou acrescentar o dígito três na frente.")
    telefone = "3" + telefone
    print(f"Telefone corrigido sem formatação: {telefone}")
    print(f"Telefone corrigido com formatação: {telefone[:4]}-{telefone[4:]}")
else:
    print("O telefone informado não tem 7 dígitos para corrigir.")
