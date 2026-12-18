# Padronização de duas listas de datas
# ---------------------------------------------------------------------------
# Objetivo : converter para um único formato as datas escritas como "15 de
#            julho de 2026" e como "07-14-2026" (mês-dia-ano). O nome do mês é
#            trocado pelo número no próprio código, sem depender do locale
#            pt_BR.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : cada data no formato dd/mm/aaaa e o total de datas.
# Exemplo  : Saída (resumo):
#            15/07/2026
#            22/08/2026
#            20/12/2028
#            14/07/2026
#            11/11/2029
#            30 datas

import time

lista_datas1 = [
    '15 de julho de 2026', '22 de agosto de 2026', '10 de outubro de 2026',
    '30 de dezembro de 2026', '14 de janeiro de 2027', '05 de março de 2027',
    '19 de maio de 2027', '07 de setembro de 2027', '12 de novembro de 2027',
    '25 de dezembro de 2027', '02 de fevereiro de 2028', '18 de abril de 2028',
    '31 de julho de 2028', '11 de outubro de 2028', '20 de dezembro de 2028',
]
lista_datas2 = [
    '07-14-2026', '09-05-2026', '11-20-2026', '01-12-2027', '03-28-2027',
    '06-15-2027', '08-02-2027', '10-31-2027', '02-14-2028', '05-22-2028',
    '09-09-2028', '12-25-2028', '04-01-2029', '07-19-2029', '11-11-2029',
]

meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

datas = []

for texto in lista_datas1:
    dia, mes, ano = texto.split(" de ")
    data_numerica = f"{dia}-{meses.index(mes) + 1}-{ano}"
    datas.append(time.strptime(data_numerica, "%d-%m-%Y"))

for texto in lista_datas2:
    datas.append(time.strptime(texto, "%m-%d-%Y"))

for data in datas:
    print(time.strftime("%d/%m/%Y", data))

print(f"{len(datas)} datas")
