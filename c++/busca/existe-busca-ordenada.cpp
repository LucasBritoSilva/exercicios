/*
 * Existe? — busca binária que devolve 1 ou 0
 * ---------------------------------------------------------------------------
 * Contexto : em outra seção do catálogo de Akuma no Mi, Vegapunk quer uma
 *            resposta numérica para cada consulta.
 * Objetivo : dizer se o código x existe em um vetor ORDENADO (crescente) usando
 *            busca binária. A função existe() devolve 1 (existe) ou 0 (não
 *            existe). É o mesmo algoritmo de busca-binaria.cpp, mudando apenas
 *            o tipo do retorno e a ordem dos parâmetros.
 * Entrada  : o código x (o vetor está fixo no código: 2 4 6 8 10 12 14).
 * Saída    : informa se x existe e qual valor existe() devolveu.
 * Exemplo  : Entrada: 8  ->  8 existe no catalogo (existe() devolveu 1).
 *            Entrada: 5  ->  5 nao existe no catalogo (existe() devolveu 0).
 */

#include <iostream>
using namespace std;

// Devolve 1 se x está em v[0..n-1] e 0 caso contrário.
// Pré-condição: v está em ordem crescente.
int existe(int n, int v[], int x) {
    int esq = -1;                       // v[esq] < x  (-1 = "antes" do vetor)
    int dir = n;                        // x <= v[dir] (n = "depois" do vetor)

    while (esq < dir - 1) {
        int meio = (esq + dir) / 2;
        if (v[meio] < x) {
            esq = meio;
        } else {
            dir = meio;
        }
    }

    if (dir < n && v[dir] == x) {
        return 1;
    }
    return 0;
}

int main() {
    int codigos[] = {2, 4, 6, 8, 10, 12, 14}; // vetor ORDENADO usado na busca
    int n = 7;
    int codigo;

    cout << "Codigos de frutas catalogadas: ";
    for (int i = 0; i < n; i++) {
        cout << codigos[i] << " ";
    }
    cout << endl;

    cout << "Codigo da fruta procurada: ";
    cin >> codigo;

    if (existe(n, codigos, codigo) == 1) {
        cout << codigo << " existe no catalogo (existe() devolveu 1)." << endl;
    } else {
        cout << codigo << " nao existe no catalogo (existe() devolveu 0)." << endl;
    }

    return 0;
}
