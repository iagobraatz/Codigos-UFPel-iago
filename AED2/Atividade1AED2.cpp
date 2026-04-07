#include <iostream>
using namespace std;

// a) Classe VetorDinamico (Estratégia Linear)
class VetorDinamicoLinear {
public:
    int* dados;   
    int tamanho; 
    int capacidade;
    long long copias;  // contador de cópias parte da d

    // Construtor → capacidade inicial = 1 (parte a)
    VetorDinamicoLinear() {
        capacidade = 1;
        tamanho = 0;
        copias = 0;
        dados = new int[capacidade];
    }

    // b) Método inserir
    void inserir(int elemento) {
        if (tamanho == capacidade) {

            // c-i) Estratégia A (Linear)
            // nova capacidade = atual + 100
             int nova_capacidade = capacidade + 100;

            int* novo = new int[nova_capacidade];
            for (int i = 0; i < tamanho; i++) {
                novo[i] = dados[i];

                     // d) Contador de cópias
                     copias++;
            }

            delete[] dados;
            dados = novo;
            capacidade = nova_capacidade;
        }
        dados[tamanho] = elemento;
        tamanho++;
    }
};

// a) Classe VetorDinamico (Estratégia Exponencial)
class VetorDinamicoExponencial {
public:
    int* dados;
    int tamanho;
    int capacidade;
    long long copias;

    // Construtor → capacidade inicial = 1 (parte a)
    VetorDinamicoExponencial() {
        capacidade = 1;
        tamanho = 0;
        copias = 0;
        dados = new int[capacidade];
    }

    // b) Método inserir
    void inserir(int elemento) {
        if (tamanho == capacidade) {

            // c-ii) Estratégia B (Exponencial)
            // nova capacidade = atual * 2
             int nova_capacidade = capacidade * 2;

            int* novo = new int[nova_capacidade];
            for (int i = 0; i < tamanho; i++) {
                novo[i] = dados[i];

                     // d) Contador de cópias
                     copias++;
            }

            delete[] dados;

            dados = novo;
            capacidade = nova_capacidade;
        }

        dados[tamanho] = elemento;
        tamanho++;
    }
};

// d) Script de teste
int main() {
    // Criação dos dois vetores
    VetorDinamicoLinear vLinear;
    VetorDinamicoExponencial vExpo;

    // Inserção de 10.000 elementos
    for (int i = 0; i < 10000; i++) {
        vLinear.inserir(i);
        vExpo.inserir(i);
    }

    // Exibição do número de cópias
    cout << "Copias (Linear): " << vLinear.copias << endl;
    cout << "Copias (Exponencial): " << vExpo.copias << endl;

    return 0;
}

// e) Conclusão
// A estratégia exponencial realiza menos cópias ao longo do tempo,
// sendo mais eficiente que a estratégia linear. Apesar de usar mais
// memória temporariamente, ela reduz o número de realocações e,
// consequentemente, o custo total.