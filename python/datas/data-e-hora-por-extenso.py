# Data e hora atuais por extenso
# ---------------------------------------------------------------------------
# Objetivo : mostrar a data e a hora atuais no formato "Dia da semana, dia de
#            mês de ano, horas:minutos". Os nomes ficam no próprio código, para
#            não depender do locale pt_BR estar instalado.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a data e a hora atuais (o exemplo é ilustrativo).
# Exemplo  : Saída (ilustrativa):
#            Sexta-feira, 18 de dezembro de 2026, 10:38

import time

dias = ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira",
        "Sexta-feira", "Sábado", "Domingo"]
meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

agora = time.localtime()

print(
    f"{dias[agora.tm_wday]}, {agora.tm_mday:02d} de {meses[agora.tm_mon - 1]} "
    f"de {agora.tm_year}, {agora.tm_hour:02d}:{agora.tm_min:02d}"
)
