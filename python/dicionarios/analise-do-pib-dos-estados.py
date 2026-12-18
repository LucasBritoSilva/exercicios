# Análise do PIB dos estados
# ---------------------------------------------------------------------------
# Objetivo : com o PIB de 2021 e 2022 de cada estado, mostrar o maior, o menor,
#            a média e o total de cada ano e os estados que mais cresceram em
#            percentual e em valor. Os valores são os do curso.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : o resumo de cada ano e os dois destaques de crescimento.
# Exemplo  : Saída (resumo):
#            2021:
#            Maior: São Paulo (2377639)
#            Menor: Roraima (16024)
#            Média: 281836.96
#            Total: 7609598
#            2022:
#            Maior: São Paulo (2719751)
#            Menor: Roraima (18203)
#            Média: 333783.11
#            Total: 9012144
#            Mais cresceu em percentual: Espírito Santo (34.6%)
#            Mais cresceu em valor: São Paulo (342112)

pib_2022 = {
    'Acre': 21374,
    'Alagoas': 76266,
    'Amapá': 20100,
    'Amazonas': 131531,
    'Bahia': 352618,
    'Ceará': 194885,
    'Distrito Federal': 286944,
    'Espírito Santo': 186337,
    'Goiás': 269628,
    'Maranhão': 124981,
    'Mato Grosso': 233390,
    'Mato Grosso do Sul': 142204,
    'Minas Gerais': 857593,
    'Paraná': 549973,
    'Paraíba': 77470,
    'Pará': 262905,
    'Pernambuco': 220814,
    'Piauí': 64028,
    'Rio de Janeiro': 949301,
    'Rio Grande do Norte': 80181,
    'Rio Grande do Sul': 581284,
    'Rondônia': 58170,
    'Roraima': 18203,
    'Santa Catarina': 428571,
    'Sergipe': 51861,
    'São Paulo': 2719751,
    'Tocantins': 51781,
}

pib_2021 = {
    'Acre': 16476,
    'Alagoas': 63202,
    'Amapá': 18469,
    'Amazonas': 116019,
    'Bahia': 305321,
    'Ceará': 166915,
    'Distrito Federal': 265847,
    'Espírito Santo': 138446,
    'Goiás': 224126,
    'Maranhão': 106916,
    'Mato Grosso': 178650,
    'Mato Grosso do Sul': 122628,
    'Minas Gerais': 682786,
    'Paraná': 487931,
    'Paraíba': 70292,
    'Pará': 215936,
    'Pernambuco': 193307,
    'Piauí': 56391,
    'Rio de Janeiro': 753824,
    'Rio Grande do Norte': 71577,
    'Rio Grande do Sul': 470942,
    'Rondônia': 51599,
    'Roraima': 16024,
    'Santa Catarina': 349275,
    'Sergipe': 45410,
    'São Paulo': 2377639,
    'Tocantins': 43650,
}

for ano, pib in [("2021", pib_2021), ("2022", pib_2022)]:
    maior = max(pib, key=pib.get)
    menor = min(pib, key=pib.get)
    total = sum(pib.values())

    print(f"{ano}:")
    print(f"Maior: {maior} ({pib[maior]})")
    print(f"Menor: {menor} ({pib[menor]})")
    print(f"Média: {total / len(pib):.2f}")
    print(f"Total: {total}")

percentuais = {}
absolutos = {}

for estado in pib_2022:
    percentuais[estado] = pib_2022[estado] / pib_2021[estado] - 1
    absolutos[estado] = pib_2022[estado] - pib_2021[estado]

destaque_percentual = max(percentuais, key=percentuais.get)
destaque_absoluto = max(absolutos, key=absolutos.get)

print(
    f"Mais cresceu em percentual: {destaque_percentual} "
    f"({percentuais[destaque_percentual]:.1%})"
)
print(f"Mais cresceu em valor: {destaque_absoluto} ({absolutos[destaque_absoluto]})")
