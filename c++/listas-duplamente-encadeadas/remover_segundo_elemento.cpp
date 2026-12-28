/*
 * Remover o segundo elemento de uma lista duplamente encadeada
 * ---------------------------------------------------------------------------
 * Contexto : o segundo vagão do Puffing Tom vai ficar na estação de Water 7.
 *            Reconecte os vagões vizinhos nos dois sentidos.
 * Objetivo : exclui o segundo nó, reconectando o primeiro ao terceiro
 *            nó e liberando a memória do elemento removido.
 * Entrada  : nenhuma entrada pelo teclado; a lista é inicializada
 *            no código com quatro inteiros (4, 2, 8, 1).
 * Saída    : a composição antes e depois de retirar o segundo vagão,
 *            que tem o número 2.
 * Exemplo  : Entrada:  (nenhuma; a lista é inicializada no código)
 *            Saída:    Vagoes do Puffing Tom: 4 2 8 1
 *                      Sem o segundo vagao: 4 8 1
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

// Complexidade: O(1), sem percorrer a lista.
void removerSegundo(No*& inicio) {
    if (inicio == nullptr || inicio->proximo == nullptr) return;
    No* segundo = inicio->proximo;
    inicio->proximo = segundo->proximo;
    if (segundo->proximo != nullptr)
        segundo->proximo->anterior = inicio;
    delete segundo;
}

int main() {
    No* inicio = nullptr;
    inserirFim(inicio, 4);
    inserirFim(inicio, 2);
    inserirFim(inicio, 8);
    inserirFim(inicio, 1);
    cout << "Vagoes do Puffing Tom: "; mostrar(inicio);
    removerSegundo(inicio);
    cout << "Sem o segundo vagao: "; mostrar(inicio);
    liberar(inicio);
    return 0;
}
