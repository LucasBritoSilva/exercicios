/*
 * Existe? — verificação recursiva
 * ---------------------------------------------------------------------------
 * Contexto : Iceburg precisa saber se um navio passou por Water 7. O último
 *            código registrado é o primeiro que a função confere.
 * Objetivo : verificar se um número x está presente em um vetor, de forma
 *            recursiva: examina o último elemento e, se não for x, repete a
 *            verificação para os n-1 primeiros. Não exige vetor ordenado.
 * Entrada  : 1) a quantidade n de navios (de 1 a 100);
 *            2) o código x do navio procurado;
 *            3) os n códigos dos navios (um por vez).
 * Saída    : informa se o navio aparece no registro do porto.
 * Exemplo  : Entrada:  5        (quantidade)
 *                      3        (código procurado)
 *                      1 2 3 4 5   (um código por vez)
 *            Saída:    O navio 3 esta no registro.
 */

#include <iostream>
using namespace std;

const int MAX_ELEMENTOS = 100;   // capacidade máxima do vetor

// Devolve true se x aparece em a[0..n-1].
bool existe_recursivo(int a[], int n, int x) {
    if (n == 0) {                       // vetor vazio: x não está
        return false;
    }
    if (a[n - 1] == x) {                // o último elemento é x
        return true;
    }
    return existe_recursivo(a, n - 1, x);   // procura nos n-1 primeiros
}

int main() {
    int n, codigo;
    int navios[MAX_ELEMENTOS];

    cout << "Navios registrados em Water 7 (1 a " << MAX_ELEMENTOS << "): ";
    while (!(cin >> n) || n < 1 || n > MAX_ELEMENTOS) {
        cin.clear();                                // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');                     // descarta o restante da linha
        cout << "Valor invalido. Digite uma quantidade de 1 a " << MAX_ELEMENTOS << ": ";
    }

    cout << "Codigo do navio procurado: ";
    cin >> codigo;

    cout << "Digite os " << n << " codigos de navios:" << endl;
    for (int i = 0; i < n; i++) {
        cout << "Navio " << i + 1 << ": ";
        cin >> navios[i];
    }

    cout << endl;
    if (existe_recursivo(navios, n, codigo)) {
        cout << "O navio " << codigo << " esta no registro." << endl;
    } else {
        cout << "O navio " << codigo << " nao esta no registro." << endl;
    }

    return 0;
}
