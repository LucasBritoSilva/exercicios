# Analisador de telefone brasileiro
# ---------------------------------------------------------------------------
# Objetivo : validar um telefone com o código +55 obrigatório, aceitando
#            espaços, parênteses e traço, com ou sem DDD e com ou sem o nono
#            dígito (8 a 11 dígitos depois do 55). O primeiro exemplo do
#            enunciado, "+55 21 9799999999", tem 10 dígitos após o DDD e por
#            isso é rejeitado.
# Entrada  : o telefone.
# Saída    : se o telefone é válido ou inválido.
# Exemplo  : Entrada:
#            +55 (21)79999-9999
#            Saída:
#            Telefone válido

telefone = input("Telefone com o código do país (+55): ")

for simbolo in [" ", "(", ")", "-"]:
    telefone = telefone.replace(simbolo, "")

numero = telefone[3:]

if telefone.startswith("+55") and numero.isdigit() and 8 <= len(numero) <= 11:
    print("Telefone válido")
else:
    print("Telefone inválido")
