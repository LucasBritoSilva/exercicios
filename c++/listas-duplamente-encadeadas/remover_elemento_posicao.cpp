/*
 * Remover o elemento de uma posição específica da lista
 * ---------------------------------------------------------------------------
 * Contexto : o terceiro vagão do Puffing Tom precisa de reparos em Water 7.
 *            O número do vagão e sua posição no trem são dados distintos.
 * Objetivo : localiza e remove o nó da terceira posição (contagem
 *            iniciada em 1), corrigindo os vínculos dos vizinhos.
 * Entrada  : nenhuma entrada pelo teclado; utiliza os inteiros fixos
 *            (4, 2, 8, 1) e a posição 3, definidos no código.
 * Saída    : a composição antes e depois de retirar o vagão de número 8,
 *            que ocupa a terceira posição.
 * Exemplo  : Entrada:  (nenhuma; a lista é inicializada no código)
 *            Saída:    Vagoes do Puffing Tom: 4 2 8 1
 *                      Sem o terceiro vagao: 4 2 1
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

// Posições começam em 1. Complexidade: O(n).
void removerPosicao(No*& inicio, int posicao) {
    if (posicao < 1) return;
    No* atual = inicio;
    for (int i = 1; i < posicao && atual != nullptr; i++)
        atual = atual->proximo;
    if (atual == nullptr) return;
    if (atual->anterior != nullptr)
        atual->anterior->proximo = atual->proximo;
    else
        inicio = atual->proximo;
    if (atual->proximo != nullptr)
        atual->proximo->anterior = atual->anterior;
    delete atual;
}

int main() {
    No* inicio = nullptr;
    inserirFim(inicio, 4);
    inserirFim(inicio, 2);
    inserirFim(inicio, 8);
    inserirFim(inicio, 1);
    cout << "Vagoes do Puffing Tom: "; mostrar(inicio);
    removerPosicao(inicio, 3);
    cout << "Sem o terceiro vagao: "; mostrar(inicio);
    liberar(inicio);
    return 0;
}
