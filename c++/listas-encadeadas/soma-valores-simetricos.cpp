/*
 * Soma de nós simétricos — carga do Thousand Sunny
 * Franky mede a carga dos compartimentos de bombordo a estibordo.
 * Some o primeiro peso ao último, o segundo ao penúltimo e assim por
 * diante. Guarde cada soma no nó correspondente da primeira metade.
 * Entrada: quantidade par de compartimentos e pesos inteiros em kg.
 * Saída: peso de cada par em kg, na ordem da primeira metade da lista.
 * Exemplo: 6  12 8 10 5 7 20 -> 32 15 15
 */
#include <iostream>
using namespace std;

struct No {
    int peso;
    No* proximo;
};

No* somaSimetricos(No* inicio, int n) {
    if (inicio == nullptr || n == 0) return nullptr;

    int metade = n / 2;
    No* fimPrimeira = inicio;
    for (int i = 1; i < metade; i++)
        fimPrimeira = fimPrimeira->proximo;

    No* segunda = fimPrimeira->proximo;
    fimPrimeira->proximo = nullptr;

    No* anterior = nullptr;
    No* atual = segunda;
    while (atual != nullptr) {
        No* proximo = atual->proximo;
        atual->proximo = anterior;
        anterior = atual;
        atual = proximo;
    }

    No* p = inicio;
    No* q = anterior;
    while (p != nullptr && q != nullptr) {
        p->peso += q->peso;
        p = p->proximo;
        q = q->proximo;
    }

    // Libera os nós da segunda metade, que não fazem parte do resultado.
    while (anterior != nullptr) {
        No* removido = anterior;
        anterior = anterior->proximo;
        delete removido;
    }
    return inicio;
}

int main() {
    int n, peso;
    No* inicio = nullptr;
    No* fim = nullptr;

    cout << "Digite uma quantidade par de compartimentos: ";
    cin >> n;
    if (n < 0 || n % 2 != 0) {
        cout << "Quantidade invalida." << endl;
        return 1;
    }

    cout << "Pesos da carga em kg, de um lado ao outro do porao: ";
    for (int i = 0; i < n; i++) {
        cin >> peso;
        No* novo = new No{peso, nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }

    inicio = somaSimetricos(inicio, n);
    for (No* p = inicio; p != nullptr; p = p->proximo)
        cout << p->peso << " ";
    cout << endl;

    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    return 0;
}
