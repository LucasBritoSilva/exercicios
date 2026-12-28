/*
 * Busca em lista ordenada — registro naval de Marineford
 * A Marinha procura um navio na lista encadeada de embarcações atracadas.
 * A busca termina assim que o código atual atinge ou supera o procurado.
 * Entrada: quantidade de navios, códigos em ordem crescente e código procurado.
 * Saída: informa se o navio consta no registro.
 * Exemplo: 4  12 18 21 35  21 -> Navio encontrado.
 */
#include <iostream>
using namespace std;

struct No {
    int codigo;
    No* proximo;
};

bool busca(No* inicio, int codigo) {
    No* atual = inicio;
    while (atual != nullptr && atual->codigo < codigo)
        atual = atual->proximo;
    return atual != nullptr && atual->codigo == codigo;
}

int main() {
    int n, codigo, codigoProcurado;
    No* inicio = nullptr;
    No* fim = nullptr;

    cout << "Quantidade de navios e codigos em ordem crescente: ";
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> codigo;
        No* novo = new No{codigo, nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }

    cout << "Codigo do navio procurado: ";
    cin >> codigoProcurado;
    cout << (busca(inicio, codigoProcurado) ? "Navio encontrado." : "Navio nao encontrado.") << endl;

    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    return 0;
}
