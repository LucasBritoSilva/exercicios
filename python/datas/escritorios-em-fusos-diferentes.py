# Escritórios em fusos horários diferentes
# ---------------------------------------------------------------------------
# Objetivo : mostrar a data e a hora atuais em São Paulo, Nova York e Tóquio e
#            informar se cada escritório está aberto (das 9h às 17h, sem
#            considerar fins de semana e feriados). Usa zoneinfo; no Windows é
#            preciso instalar o pacote tzdata.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : cidade, data, hora e situação de cada escritório (o exemplo é
#            ilustrativo).
# Exemplo  : Saída (ilustrativa):
#            São Paulo: 18/12/2026 11:38 - aberto
#            Nova York: 18/12/2026 09:38 - aberto
#            Tóquio: 18/12/2026 23:38 - fechado

from datetime import datetime
from zoneinfo import ZoneInfo

escritorios = [
    ("São Paulo", "America/Sao_Paulo"),
    ("Nova York", "America/New_York"),
    ("Tóquio", "Asia/Tokyo"),
]

for cidade, fuso in escritorios:
    agora = datetime.now(ZoneInfo(fuso))

    if 9 <= agora.hour < 17:
        situacao = "aberto"
    else:
        situacao = "fechado"

    print(f"{cidade}: {agora:%d/%m/%Y %H:%M} - {situacao}")
