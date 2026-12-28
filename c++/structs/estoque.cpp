/*
 * Estoque de suprimentos do Thousand Sunny
 * ---------------------------------------------------------------------------
 * Contexto : Sanji confere a despensa antes da próxima expedição dos Chapéus
 *            de Palha. Os preços estão em milhares de berries. A carne só
 *            entra na conta se o Luffy não chegar primeiro.
 * Objetivo : cadastrar 3 suprimentos (nome, preço e quantidade), listá-los,
 *            calcular o valor total em estoque, buscar um suprimento pelo nome e
 *            reajustar o preço de um suprimento por um percentual. As funções
 *            recebem o vetor de estruturas Suprimento por ponteiro.
 * Entrada  : (nesta ordem)
 *            1) para cada um dos 3 suprimentos: nome (pode ter espaços), preço
 *               (use PONTO como separador decimal, ex.: 5.50) e quantidade;
 *            2) o nome exato do suprimento que deseja buscar;
 *            3) o índice (0, 1 ou 2) do suprimento que terá o preço reajustado;
 *            4) o percentual de aumento (ex.: 10 para +10%).
 * Saída    : a lista de suprimentos, o valor total em estoque, o resultado da busca
 *            e o estoque atualizado.
 * Exemplo  : Suprimentos digitados (um dado por linha):
 *               Carne salgada / 5.50 / 10
 *               Tangerina / 7 / 4
 *               Arroz / 6.25 / 3
 *            Busca: Tangerina | Índice: 1 | Percentual: 10
 *            Saída (resumo): Total em mil berries: 101.75
 *                            Novo preco de Tangerina em mil berries: 7.70
 */

#include <iomanip>     // fixed e setprecision: preços com 2 casas decimais
#include <iostream>
#include <string>
using namespace std;

const int QTD_SUPRIMENTOS = 3;   // itens diferentes na despensa

struct Suprimento {
    string nome;
    float preco;
    int quantidade;
};

// Lê do teclado os dados de 'tamanho' suprimentos e guarda no vetor estoque.
void cadastrarSuprimentos(Suprimento* estoque, int tamanho) {
    for (int i = 0; i < tamanho; i++) {
        cout << "--- Suprimento " << i + 1 << " de " << tamanho << " ---" << endl;
        cout << "Nome (pode ter espacos): ";
        getline(cin >> ws, estoque[i].nome);     // "cin >> ws" descarta o Enter que sobrou da leitura anterior
        cout << "Preco em milhares de berries (use ponto, ex.: 5.50): ";
        cin >> estoque[i].preco;
        cout << "Quantidade a bordo: ";
        cin >> estoque[i].quantidade;
    }
}

// Mostra todos os suprimentos, cada um com seu índice.
void listarSuprimentos(const Suprimento* estoque, int tamanho) {
    for (int i = 0; i < tamanho; i++) {
        cout << "[" << i << "] " << estoque[i].nome
             << " | Preco em mil berries: " << estoque[i].preco
             << " | Quantidade: " << estoque[i].quantidade << endl;
    }
}

// Soma preço x quantidade de todos os suprimentos.
float valorTotalEstoque(const Suprimento* estoque, int tamanho) {
    float total = 0;
    for (int i = 0; i < tamanho; i++) {
        total += estoque[i].preco * estoque[i].quantidade;
    }
    return total;
}

// Procura um suprimento pelo nome e mostra o resultado. Devolve o índice do suprimento
// ou -1 se ele não for encontrado.
int buscarSuprimentoPorNome(const Suprimento* estoque, int tamanho, const string& nome) {
    for (int i = 0; i < tamanho; i++) {
        if (nome == estoque[i].nome) {
            cout << "Suprimento encontrado: [" << i << "] " << estoque[i].nome
                 << " | Preco em mil berries: " << estoque[i].preco
                 << " | Quantidade: " << estoque[i].quantidade << endl;
            return i;
        }
    }
    cout << "Suprimento nao encontrado." << endl;
    return -1;
}

// Aumenta o preço do suprimento na posição 'indice' em 'percentual' por cento.
void aumentarPreco(Suprimento* estoque, int indice, float percentual) {
    estoque[indice].preco *= (1 + (percentual / 100));
}

int main() {
    Suprimento estoque[QTD_SUPRIMENTOS];

    cout << fixed << setprecision(2);            // números decimais sempre com 2 casas

    cadastrarSuprimentos(estoque, QTD_SUPRIMENTOS);

    cout << endl << "=== Despensa do Thousand Sunny ===" << endl;
    listarSuprimentos(estoque, QTD_SUPRIMENTOS);
    cout << "Total em mil berries: " << valorTotalEstoque(estoque, QTD_SUPRIMENTOS) << endl;

    string nome;
    cout << endl << "Digite o nome do suprimento que deseja buscar: ";
    getline(cin >> ws, nome);
    buscarSuprimentoPorNome(estoque, QTD_SUPRIMENTOS, nome);

    int indice;
    float percentual;
    cout << endl << "Indice do suprimento para reajuste (0 a " << QTD_SUPRIMENTOS - 1 << "): ";
    while (!(cin >> indice) || indice < 0 || indice >= QTD_SUPRIMENTOS) {
        cin.clear();                             // limpa o estado de erro (ex.: digitou letras)
        cin.ignore(1000, '\n');                  // descarta o restante da linha
        cout << "Indice invalido. Digite um valor de 0 a " << QTD_SUPRIMENTOS - 1 << ": ";
    }
    cout << "Digite o percentual de aumento (ex.: 10 para +10%): ";
    cin >> percentual;

    aumentarPreco(estoque, indice, percentual);
    cout << "Novo preco de " << estoque[indice].nome << " em mil berries: " << estoque[indice].preco << endl;

    cout << endl << "=== Estoque atualizado ===" << endl;
    listarSuprimentos(estoque, QTD_SUPRIMENTOS);

    return 0;
}
