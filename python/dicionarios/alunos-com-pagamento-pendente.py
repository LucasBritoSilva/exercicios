# Alunos com pagamento pendente
# ---------------------------------------------------------------------------
# Objetivo : descobrir quantos e quais alunos ainda não pagaram os R$ 2000 do
#            curso, somando os pagamentos de cada um.
# Entrada  : nenhuma; os dados estão definidos no código.
# Saída    : a quantidade de devedores e quanto falta para cada um.
# Exemplo  : Saída:
#            5 alunos estão devendo
#            Ciclano: faltam R$ 1000
#            Beltrano: faltam R$ 1900
#            João: faltam R$ 900
#            Lira: faltam R$ 1000
#            Alon: faltam R$ 1990

pagamentos_alunos = {
    'André': [2000],
    'Fulano': [1000, 1000],
    'Ciclano': [500, 500],
    'Beltrano': [100],
    'João': [100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100],
    'Amanda': [200, 300, 250, 250, 500, 400, 100],
    'Lira': [1000],
    'Alon': [10],
}

preco_curso = 2000
devedores = {}

for aluno, pagamentos in pagamentos_alunos.items():
    pago = sum(pagamentos)

    if pago < preco_curso:
        devedores[aluno] = preco_curso - pago

print(f"{len(devedores)} alunos estão devendo")

for aluno, falta in devedores.items():
    print(f"{aluno}: faltam R$ {falta}")
