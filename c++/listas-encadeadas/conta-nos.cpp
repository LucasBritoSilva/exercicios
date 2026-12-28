/*
 * Contagem de nós — escalas do Going Merry
 * Cada nó representa uma parada dos Chapéus de Palha. Voltar à mesma ilha
 * conta como uma nova escala. Percorra a lista para contar as paradas.
 * Entrada: quantidade de escalas e códigos inteiros das ilhas.
 * Saída: total de escalas.
 * Exemplo: 4  12 7 12 5 -> Total de escalas: 4
 */
#include <iostream>
using namespace std;

struct No {
    int codigoIlha;
    No* proximo;
};

int contarEscalas(No* inicio) {
    int quantidade = 0;
    for (No* atual = inicio; atual != nullptr; atual = atual->proximo)
        quantidade++;
    return quantidade;
}

int main() {
    int n, codigoIlha;
    No* inicio = nullptr;
    No* fim = nullptr;

    cout << "Quantidade de escalas e codigos das ilhas: ";
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> codigoIlha;
        No* novo = new No{codigoIlha, nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }

    cout << "Total de escalas: " << contarEscalas(inicio) << endl;
    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    return 0;
}
