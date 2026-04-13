#include <iostream>
#include <vector>
#include <string>
using namespace std;

struct NoTrie {
    NoTrie* filhos[26];
    bool ehPalavra;

    NoTrie() {
        for (int i = 0; i < 26; i++) filhos[i] = nullptr;
        ehPalavra = false;
    }
};

class Trie {
private:
    NoTrie* raiz;

    void coletarPalavras(NoTrie* no, string atual, vector<string>& resultado) {
        if (no->ehPalavra) {
            resultado.push_back(atual);
        }

        for (int i = 0; i < 26; i++) {
            if (no->filhos[i] != nullptr) {
                coletarPalavras(no->filhos[i], atual + char('a' + i), resultado);
            }
        }
    }

public:
    Trie() {
        raiz = new NoTrie();
    }

    void inserir(const string& palavra) {
        NoTrie* atual = raiz;
        for (char c : palavra) {
            int indice = c - 'a';
            if (atual->filhos[indice] == nullptr) {
                atual->filhos[indice] = new NoTrie();
            }
            atual = atual->filhos[indice];
        }
        atual->ehPalavra = true;
    }

    vector<string> buscar_por_prefixo(string prefixo) {
        vector<string> resultado;
        NoTrie* atual = raiz;

        for (char c : prefixo) {
            int indice = c - 'a';
            if (atual->filhos[indice] == nullptr) {
                return resultado; // i
            }
            atual = atual->filhos[indice];
        }

        if (atual->ehPalavra) {
            resultado.push_back(prefixo); // ii
        }

        coletarPalavras(atual, prefixo, resultado);
        return resultado;
    }
};

int main() {
    Trie trie;

    int n;
    cout << "Digite a quantidade de palavras: ";
    cin >> n;

    cout << "Digite as palavras da Trie:\n";
    string palavra;
    for (int i = 0; i < n; i++) {
        cin >> palavra;
        trie.inserir(palavra);
    }

    string prefixo;
    cout << "Digite o prefixo: ";
    cin >> prefixo;

    vector<string> resultado = trie.buscar_por_prefixo(prefixo);

    cout << "Resultado:\n";

    if (resultado.empty()) {
        cout << "Lista vazia\n";
    } else {
        cout << "Prefixo: " << prefixo << '\n';
        for (const string& s : resultado) {
            cout << s << '\n';
        }
    }

    return 0;
}