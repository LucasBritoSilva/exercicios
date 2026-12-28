/*
 * Comparação de listas — os mapas de Nami e Zoro
 * Zoro garante que seguiu o mapa. Compare as duas listas de escalas.
 * As rotas coincidem se tiverem o mesmo tamanho e os mesmos códigos
 * de ilha nas mesmas posições.
 * Entrada: quantidade e códigos das escalas de Nami, depois os de Zoro.
 * Saída: a mensagem "Rotas iguais." ou "Rotas diferentes."
 * Exemplo: 3  4 8 15   3  4 15 8 -> Rotas diferentes.
 */
#include <iostream>
using namespace std;

struct No {
    int codigoIlha;
    No* proximo;
};

No* lerLista(int n) {
    No* inicio = nullptr;
    No* fim = nullptr;
    for (int i = 0, codigoIlha; i < n; i++) {
        cin >> codigoIlha;
        No* novo = new No{codigoIlha, nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }
    return inicio;
}

bool iguais(No* a, No* b) {
    while (a != nullptr && b != nullptr) {
        if (a->codigoIlha != b->codigoIlha) return false;
        a = a->proximo;
        b = b->proximo;
    }
    return a == nullptr && b == nullptr;
}

void liberar(No* p) {
    while (p != nullptr) {
        No* removido = p;
        p = p->proximo;
        delete removido;
    }
}

int main() {
    int n, m;
    cout << "Rota de Nami - quantidade e codigos das ilhas: ";
    cin >> n;
    No* rotaNami = lerLista(n);

    cout << "Rota de Zoro - quantidade e codigos das ilhas: ";
    cin >> m;
    No* rotaZoro = lerLista(m);

    cout << (iguais(rotaNami, rotaZoro) ? "Rotas iguais." : "Rotas diferentes.") << endl;
    liberar(rotaNami);
    liberar(rotaZoro);
    return 0;
}
