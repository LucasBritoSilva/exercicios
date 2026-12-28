/*
 * Busca sequencial em vetor ordenado
 * ---------------------------------------------------------------------------
 * Contexto : a Marinha arquiva cartazes por recompensa crescente. Os valores
 *            são fictícios e podem se repetir. Queremos o primeiro cartaz
 *            com o valor procurado ou a posição de inserção de um novo.
 * Objetivo : em um vetor ORDENADO (crescente), encontrar a posição k do
 *            primeiro elemento maior ou igual a x (se todos forem menores
 *            que x, k = n). Assim, k é a posição onde x está (se existir) ou
 *            onde x deveria ser inserido para manter o vetor ordenado.
 * Entrada  : o valor x em milhões de berries. Vetor fixo: 10 20 20 30 40.
 * Saída    : a posição k e o que ela significa (a contagem começa em 0).
 * Exemplo  : Entrada: 20 -> k = 1: 20 foi encontrado nessa posicao.
 *            Entrada: 25 -> k = 3: 25 entraria nessa posicao.
 *            Entrada: 50 -> k = 5: 50 entraria nessa posicao.
 */

#include <iostream>
using namespace std;

// Devolve a posição do primeiro elemento >= x (ou n, se todos forem menores que x).
// Pré-condição: v[0..n-1] está em ordem crescente.
int busca_ordenada(int v[], int n, int x) {
    int k = 0;
    while (k < n && v[k] < x) {         // avança enquanto os elementos forem menores que x
        k++;
    }
    return k;
}

int main() {
    int recompensas[] = {10, 20, 20, 30, 40};     // dois cartazes têm a mesma recompensa
    int n = 5;
    int valor;

    cout << "Recompensas da Marinha (milhoes de berries): ";
    for (int i = 0; i < n; i++) {
        cout << recompensas[i] << " ";
    }
    cout << endl;

    cout << "Valor da recompensa em milhoes: ";
    cin >> valor;

    int k = busca_ordenada(recompensas, n, valor);

    if (k < n && recompensas[k] == valor) {
        cout << "k = " << k << ": " << valor << " foi encontrado nessa posicao." << endl;
    } else {
        cout << "k = " << k << ": " << valor << " entraria nessa posicao." << endl;
    }

    return 0;
}
