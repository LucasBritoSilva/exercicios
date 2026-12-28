/*
 * Remoção em lista ordenada — mural de procurados da Marinha
 * Retire o primeiro cartaz com a recompensa indicada. Se o valor não
 * aparecer no mural, a lista permanece como estava.
 * Entrada: quantidade de cartazes, recompensas em ordem crescente e valor
 *          a remover, em milhões de berries.
 * Saída: recompensas dos cartazes restantes.
 * Exemplo: 5  10 30 30 50 80  30 -> 10 30 50 80
 */
#include <iostream>
using namespace std;

struct No {
    int recompensa;
    No* proximo;
};

No* remover(No* inicio, int recompensa) {
    if (inicio == nullptr) return nullptr;

    if (inicio->recompensa == recompensa) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
        return inicio;
    }

    No* anterior = inicio;
    No* atual = inicio->proximo;
    while (atual != nullptr && atual->recompensa < recompensa) {
        anterior = atual;
        atual = atual->proximo;
    }

    if (atual != nullptr && atual->recompensa == recompensa) {
        anterior->proximo = atual->proximo;
        delete atual;
    }
    return inicio;
}

int main() {
    int n, recompensa;
    No* inicio = nullptr;

    cout << "Quantidade de cartazes no mural: ";
    cin >> n;
    cout << "Recompensas em ordem crescente (milhoes de berries): ";
    for (int i = 0; i < n; i++) {
        cin >> recompensa;
        No* novo = new No{recompensa, nullptr};
        if (inicio == nullptr) inicio = novo;
        else {
            No* fim = inicio;
            while (fim->proximo != nullptr) fim = fim->proximo;
            fim->proximo = novo;
        }
    }

    cout << "Recompensa a retirar em milhoes: ";
    cin >> recompensa;
    inicio = remover(inicio, recompensa);

    for (No* p = inicio; p != nullptr; p = p->proximo)
        cout << p->recompensa << " ";
    cout << endl;

    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    return 0;
}
