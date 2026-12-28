/*
 * Contar os nós de uma lista duplamente encadeada
 * ---------------------------------------------------------------------------
 * Contexto : na estação de Water 7, a equipe do Puffing Tom confere a
 *            formação do trem. Cada nó representa um vagão numerado.
 * Objetivo : percorre os nós e incrementa um contador para obter
 *            quantos elementos existem, sem alterar os nós.
 * Entrada  : nenhuma entrada pelo teclado; a lista contém os
 *            quatro inteiros fixos (4, 2, 8, 1).
 * Saída    : a composição antes e depois da contagem e o total de vagões.
 *            A contagem não altera a lista.
 * Exemplo  : Entrada:  (nenhuma; a lista é inicializada no código)
 *            Saída:    Vagoes antes da contagem: 4 2 8 1
 *                      Total de vagoes: 4
 *                      Vagoes depois da contagem: 4 2 8 1
 */
#include <iostream>
using namespace std;

struct No {
    int numeroVagao;
    No* anterior;
    No* proximo;
};

void inserirFim(No*& inicio, int numeroVagao) {
    No* novo = new No{numeroVagao, nullptr, nullptr};
    if (inicio == nullptr) {
        inicio = novo;
        return;
    }
    No* atual = inicio;
    while (atual->proximo != nullptr) atual = atual->proximo;
    atual->proximo = novo;
    novo->anterior = atual;
}

void mostrar(No* inicio) {
    for (No* atual = inicio; atual != nullptr; atual = atual->proximo)
        cout << atual->numeroVagao << " ";
    cout << "\n";
}

void liberar(No*& inicio) {
    while (inicio != nullptr) {
        No* proximo = inicio->proximo;
        delete inicio;
        inicio = proximo;
    }
}

// Complexidade: O(n).
int contarElementos(No* inicio) {
    int quantidade = 0;
    for (No* atual = inicio; atual != nullptr; atual = atual->proximo)
        quantidade++;
    return quantidade;
}

int main() {
    No* inicio = nullptr;
    inserirFim(inicio, 4);
    inserirFim(inicio, 2);
    inserirFim(inicio, 8);
    inserirFim(inicio, 1);
    cout << "Vagoes antes da contagem: "; mostrar(inicio);
    cout << "Total de vagoes: " << contarElementos(inicio) << "\n";
    cout << "Vagoes depois da contagem: "; mostrar(inicio);
    liberar(inicio);
    return 0;
}
