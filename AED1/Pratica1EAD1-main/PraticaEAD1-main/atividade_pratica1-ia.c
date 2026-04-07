#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int isNice(const char *s, int start, int end) {
    int lower[26] = {0};
    int upper[26] = {0};

    for (int i = start; i <= end; i++) {
        char c = s[i];
        if (c >= 'a' && c <= 'z')
            lower[c - 'a'] = 1;
        else if (c >= 'A' && c <= 'Z')
            upper[c - 'A'] = 1;
    }

    for (int i = 0; i < 26; i++) {
        if (lower[i] != upper[i]) {
            if (lower[i] || upper[i])
                return 0; // falso
        }
    }
    return 1; // verdadeiro
}

char* longestNiceSubstring(char* s) {
    int n = strlen(s);
    int maxLen = 0;
    int startIndex = -1;

    for (int i = 0; i < n; i++) {
        for (int j = i; j < n; j++) {
            if (isNice(s, i, j)) {
                int len = j - i + 1;
                if (len > maxLen) {
                    maxLen = len;
                    startIndex = i;
                }
            }
        }
    }

    if (maxLen == 0) {
        char *empty = malloc(1);
        empty[0] = '\0';
        return empty;
    }

    char *res = malloc(maxLen + 1);
    strncpy(res, s + startIndex, maxLen);
    res[maxLen] = '\0';
    return res;
}

int main() {
    char s[105];
    printf("Digite a string: ");
    scanf("%s", s);

    char *result = longestNiceSubstring(s);
    printf("Maior substring nice: \"%s\"\n", result);

    free(result);
    return 0;
}
