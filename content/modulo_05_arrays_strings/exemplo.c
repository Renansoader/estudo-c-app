#include <stdio.h>
#include <string.h>

int main(void) {
    int notas[3] = {7, 8, 9};

    for (int i = 0; i < 3; i++) {
        printf("Nota %d: %d\n", i, notas[i]);
    }

    char nome[20] = "Renan";
    printf("Nome: %s\n", nome);
    printf("Tamanho do nome: %d\n", (int)strlen(nome));

    return 0;
}
