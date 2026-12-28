/*
 * Busca sequencial (do fim para o início)
 * ---------------------------------------------------------------------------
 * Contexto : Nami consulta o diário do Going Merry para localizar a última
 *            visita a um porto. Cada escala ocupa uma posição do vetor.
 * Objetivo : procurar x em um vetor percorrendo-o do último elemento para o
 *            primeiro. Devolve a posição da ÚLTIMA ocorrência de x ou -1 se x
 *            não existir. Não exige que o vetor esteja ordenado.
 * Entrada  : o código x de um porto. O diário contém a sequência fixa
 *            4 8 15 16 23 42.
 * Saída    : a posição da última visita (a contagem começa em 0) ou
 *            aviso de que o porto não aparece no diário.
 * Exemplo  : 23 -> 23 foi encontrado na posicao 4 (a contagem comeca em 0).
 *            99 -> 99 nao foi encontrado no diario.
 */

#include <iostream>
using namespace std;

// Devolve a posição da última ocorrência de x em v[0..n-1], ou -1 se x não existir.
int busca_sequencial(int v[], int n, int x) {
    int k = n - 1;
    while (k >= 0 && v[k] != x) {       // recua enquanto não achar x
        k--;
    }
    return k;                           // k == -1 quando percorreu tudo sem achar x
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

    int posicao = busca_sequencial(portos, n, codigo);

    if (posicao >= 0) {
        cout << codigo << " foi encontrado na posicao " << posicao << " (a contagem comeca em 0)." << endl;
    } else {
        cout << codigo << " nao foi encontrado no diario." << endl;
    }

    return 0;
}
