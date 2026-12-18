# Comparativo de consumo de combustível
# ---------------------------------------------------------------------------
# Objetivo : ler cinco modelos de carro e quantos km cada um faz por litro,
#            mostrar os litros e o custo de cada um para rodar 1000 km
#            (gasolina a R$ 2.25) e indicar o mais econômico.
# Entrada  : para cada um dos 5 veículos, o nome e o consumo em km por litro,
#            um valor por linha.
# Saída    : o relatório de cada carro e o modelo de menor consumo.
# Exemplo  : Entrada:
#            fusca
#            7
#            gol
#            10
#            uno
#            12.5
#            Vectra
#            9
#            Peugeout
#            14.5
#            Saída:
#            Comparativo de Consumo de Combustível
#            Veículo 1
#            Veículo 2
#            Veículo 3
#            Veículo 4
#            Veículo 5
#            Relatório Final
#            1 - fusca      -   7.0 -  142.9 litros - R$ 321.43
#            2 - gol        -  10.0 -  100.0 litros - R$ 225.00
#            3 - uno        -  12.5 -   80.0 litros - R$ 180.00
#            4 - Vectra     -   9.0 -  111.1 litros - R$ 250.00
#            5 - Peugeout   -  14.5 -   69.0 litros - R$ 155.17
#            O menor consumo é do Peugeout.

modelos = []
consumos = []

print("Comparativo de Consumo de Combustível")

for numero in range(1, 6):
    print(f"Veículo {numero}")
    modelos.append(input("Nome: "))
    consumos.append(float(input("Km por litro: ")))

print("Relatório Final")

for posicao in range(5):
    litros = 1000 / consumos[posicao]
    custo = litros * 2.25
    print(f"{posicao + 1} - {modelos[posicao]:<10} - {consumos[posicao]:5.1f} - "
          f"{litros:6.1f} litros - R$ {custo:.2f}")

economico = consumos.index(max(consumos))

print(f"O menor consumo é do {modelos[economico]}.")
