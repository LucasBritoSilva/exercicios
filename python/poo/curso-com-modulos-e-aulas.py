# Curso com módulos e aulas
# ---------------------------------------------------------------------------
# Objetivo : criar Aula(titulo, duracao, data_publicacao), Modulo(nome) e
#            Curso(nome). Guardar duração em minutos inteiros positivos e a
#            data como datetime.date. Cada módulo possui sua própria lista de
#            aulas; cada curso, sua própria lista de módulos. Implementar
#            adicionar_aula(aula) e adicionar_modulo(modulo), sem repetir a
#            mesma instância na respectiva lista, retornando True no sucesso
#            ou False na duplicação. Objetos distintos com o mesmo título
#            podem coexistir. Criar duracao_total() em Modulo e Curso, ambos
#            retornando zero quando vazios, e exibir_programa() em Curso.
# Entrada  : nenhuma; criar Curso("Python") com os módulos "Fundamentos"
#            e "POO". No primeiro, adicionar Aula("Variáveis", 15,
#            date(2026, 12, 1)) e Aula("Funções", 25, date(2026, 12, 2)).
#            No segundo, adicionar Aula("Classes", 30, date(2026, 12, 3)).
#            Tentar adicionar novamente a mesma instância de "Classes" ao
#            módulo POO e a mesma instância do módulo POO ao curso.
# Saída    : os retornos das duas tentativas de duplicação e o programa do
#            curso, na ordem de inclusão, com datas no formato DD/MM/AAAA,
#            duração por módulo e duração total. Exibir cada aula com
#            dois espaços antes do título.
# Exemplo  : Saída:
#            False
#            False
#            Curso: Python
#            Módulo: Fundamentos - 40 min
#              Variáveis - 15 min - 01/12/2026
#              Funções - 25 min - 02/12/2026
#            Módulo: POO - 30 min
#              Classes - 30 min - 03/12/2026
#            Duração total: 70 min

from datetime import date

# TODO: crie as três classes e monte o cenário descrito no cabeçalho.
# Dica: faça o curso consultar os módulos e cada módulo consultar suas aulas.
