/*
 * Busca sequencial recursiva
 * ---------------------------------------------------------------------------
 * Contexto : Nami consulta o diário do Going Merry para localizar a primeira
 *            visita a um porto. Cada escala ocupa uma posição do vetor.
 * Objetivo : procurar x em v[i..n-1] de forma recursiva, examinando um
 *            elemento por chamada, da esquerda para a direita. Devolve a
 *            posição da PRIMEIRA ocorrência de x ou -1 se x não existir.
 *            Não exige que o vetor esteja ordenado.
 * Entrada  : o código x de um porto. O diário contém a sequência fixa
 *            4 8 15 16 23 42.
 * Saída    : a posição da primeira visita (a contagem começa em 0) ou
 *            aviso de que o porto não aparece no diário.
 * Exemplo  : 23 -> 23 foi encontrado na posicao 4 (a contagem comeca em 0).
 *            99 -> 99 nao foi encontrado no diario.
 */

#include <iostream>
using namespace std;

// Procura x a partir da posição i. Devolve a posição de x ou -1 se não encontrar.
int busca_sequencial_recursiva(int v[], int n, int x, int i) {
    if (i == n) {                       // passou do último elemento: não achou
        return -1;
    }

    if (v[i] == x) {                    // achou na posição i
        return i;
    }

    return busca_sequencial_recursiva(v, n, x, i + 1);   // tenta a posição seguinte
}

int main() {
    int portos[] = {4, 8, 15, 16, 23, 42};
    int n = 6;
    int codigo;

    cout << "Diario do Going Merry (codigos dos portos): ";
    for (int i = 0; i < n; i++) {
        cout << portos[i] << " ";
    }
    cout << endl;

    cout << "Codigo do porto procurado: ";
    cin >> codigo;

    int posicao = busca_sequencial_recursiva(portos, n, codigo, 0);   // começa pela posição 0

    if (posicao >= 0) {
        cout << codigo << " foi encontrado na posicao " << posicao << " (a contagem comeca em 0)." << endl;
    } else {
        cout << codigo << " nao foi encontrado no diario." << endl;
    }

    return 0;
}
