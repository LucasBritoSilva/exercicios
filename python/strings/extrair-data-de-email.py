# Extração de data de um e-mail
# ---------------------------------------------------------------------------
# Objetivo : encontrar a data no formato dia/mês/ano, com qualquer quantidade
#            de dígitos, em um texto que tem apenas uma data e não usa "/" em
#            outro lugar.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a data encontrada.
# Exemplo  : Saída:
#            Data encontrada: 10/12/2025

texto_email = """Prezados,
Segue em anexo contrato para aprovação e assinatura até o dia 10/12/2025
Favor se atentar ao prazo de conclusão para evitar o cancelamento do serviço.
Att.,
Fulano Beltrano"""

inicio = texto_email.find("/")
fim = texto_email.rfind("/") + 1

while inicio > 0 and texto_email[inicio - 1].isdigit():
    inicio -= 1

while fim < len(texto_email) and texto_email[fim].isdigit():
    fim += 1

print(f"Data encontrada: {texto_email[inicio:fim]}")
