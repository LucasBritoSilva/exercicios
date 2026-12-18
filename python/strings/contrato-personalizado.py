# Contrato de serviços personalizado
# ---------------------------------------------------------------------------
# Objetivo : preencher o modelo de contrato com os dados do cliente,
#            substituindo os marcadores do texto. Como o modelo não tem campo
#            para a duração pedida no enunciado, ela é incluída como cláusula
#            antes do encerramento.
# Entrada  : nome, CPF, rua, cidade, estado, duração em meses e data da
#            assinatura (dd/mm/aaaa), um por linha.
# Saída    : o contrato preenchido.
# Exemplo  : Entrada:
#            Ana Souza
#            123.456.789-00
#            Rua das Flores, 10
#            Recife
#            PE
#            12
#            05/03/2026
#            Saída (resumo):
#            CONTRATO DE PRESTAÇÃO DE SERVIÇOS PROFISSIONAIS
#            CLAUSULA SEGUNDA - O contrato terá duração de 12 meses.
#            05/03/2026.
#                Contratante - Ana Souza ...

texto_contrato = """
CONTRATO DE PRESTAÇÃO DE SERVIÇOS PROFISSIONAIS

		Pelo presente instrumento particular de Contrato de Prestação de Serviços Contábeis, de um lado NOME_CONTRATANTE inscrita no CPF, sob nº CPF_CONTRATANTE,doravante denominada CONTRATANTE, residente e domiciliado(a)  à RUA_CONTRATANTE, Cidade CIDADE_CONTRATANTE, Estado ESTADO_CONTRATANTE, e o Contabilista Fulano, com escritório à Qualquer Lugar, Cidade Rio de Janeiro Estado RJ , inscrito no CNPJ Nº 22222222000100, doravante CONTRATADO(A), mediante as cláusulas e condições seguintes, tem justo e “Contratado” o que se segue:

CLAUSULA PRIMEIRA - A contratante neste ato, contrata os serviços profissionais do contratado(a) nas seguintes àreas:
		
1. Escrituração Contábil.
1.1 - Classificação da contabilidade de acordo com  normas e princípios contábeis vigentes;
1.2 - Emissão de Balancetes:
1.3 - Elaboração de Balanço anual e Demonstrativo de Resultado.
		
E por estarem de comum acordo, assinam o presente instrumento em duas vias, de igual teor e forma, na presença das testemunhas abaixo.


DIA_DATA/MES_DATA/ANO_DATA.


_________________________________                      __________________________
    Contratante - NOME_CONTRATANTE                                     Contratado(a)


"""

nome = input("Nome completo: ")
cpf = input("CPF: ")
rua = input("Endereço (rua e número): ")
cidade = input("Cidade: ")
estado = input("Estado: ")
duracao = int(input("Duração do contrato em meses: "))
dia, mes, ano = input("Data da assinatura (dd/mm/aaaa): ").split("/")

clausula = f"CLAUSULA SEGUNDA - O contrato terá duração de {duracao} meses.\n\n"

contrato = texto_contrato.replace("E por estarem", clausula + "E por estarem")
contrato = contrato.replace("NOME_CONTRATANTE", nome)
contrato = contrato.replace("CPF_CONTRATANTE", cpf)
contrato = contrato.replace("RUA_CONTRATANTE", rua)
contrato = contrato.replace("CIDADE_CONTRATANTE", cidade)
contrato = contrato.replace("ESTADO_CONTRATANTE", estado)
contrato = contrato.replace("DIA_DATA", dia)
contrato = contrato.replace("MES_DATA", mes)
contrato = contrato.replace("ANO_DATA", ano)

print(contrato)
