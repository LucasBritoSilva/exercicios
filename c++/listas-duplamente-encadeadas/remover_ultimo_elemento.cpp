/*
 * Remover o último elemento de uma lista duplamente encadeada
 * ---------------------------------------------------------------------------
 * Contexto : o Puffing Tom chegou a Water 7. Desengate o último vagão da
 *            composição, partindo do primeiro.
 * Objetivo : percorre a lista até o último nó, desconecta esse nó e
 *            libera sua memória, preservando os anteriores.
 * Entrada  : nenhuma entrada pelo teclado; a lista inicial contém
 *            quatro inteiros fixos (4, 2, 8, 1).
 * Saída    : a composição antes e depois de retirar o vagão de número 1,
 *            que é o último da lista.
 * Exemplo  : Entrada:  (nenhuma; a lista é inicializada no código)
 *            Saída:    Vagoes do Puffing Tom: 4 2 8 1
 *                      Sem o ultimo vagao: 4 2 8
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

// Complexidade: O(n), pois percorre até o último nó.
void removerUltimo(No*& inicio) {
    if (inicio == nullptr) return;
    No* atual = inicio;
    while (atual->proximo != nullptr) atual = atual->proximo;
    if (atual->anterior != nullptr)
        atual->anterior->proximo = nullptr;
    else
        inicio = nullptr;
    delete atual;
}

int main() {
    No* inicio = nullptr;
    inserirFim(inicio, 4);
    inserirFim(inicio, 2);
    inserirFim(inicio, 8);
    inserirFim(inicio, 1);
    cout << "Vagoes do Puffing Tom: "; mostrar(inicio);
    removerUltimo(inicio);
    cout << "Sem o ultimo vagao: "; mostrar(inicio);
    liberar(inicio);
    return 0;
}
