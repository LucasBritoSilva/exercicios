/*
 * Cópia de lista para vector — caderno de Robin
 * Robin separou as páginas do caderno de tradução em uma lista encadeada.
 * Copie os números para um vector, mantendo a ordem e as repetições.
 * Entrada: quantidade de páginas e seus números.
 * Saída: conteúdo do vector.
 * Exemplo: 4  18 5 7 5 -> Paginas no vector: 18 5 7 5
 */
#include <iostream>
#include <vector>
using namespace std;

struct No {
    int pagina;
    No* proximo;
};

vector<int> copiarParaVetor(No* inicio) {
    vector<int> resultado;
    for (No* atual = inicio; atual != nullptr; atual = atual->proximo)
        resultado.push_back(atual->pagina);
    return resultado;
}

int main() {
    int n, pagina;
    No* inicio = nullptr;
    No* fim = nullptr;

    cout << "Quantidade de paginas e numeros na ordem de leitura: ";
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> pagina;
        No* novo = new No{pagina, nullptr};
        if (inicio == nullptr) inicio = novo;
        else fim->proximo = novo;
        fim = novo;
    }

    vector<int> resultado = copiarParaVetor(inicio);
    cout << "Paginas no vector: ";
    for (int x : resultado) cout << x << " ";
    cout << endl;

    while (inicio != nullptr) {
        No* removido = inicio;
        inicio = inicio->proximo;
        delete removido;
    }
    return 0;
}
