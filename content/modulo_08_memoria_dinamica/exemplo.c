#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int quantidade = 3;
    int *numeros = malloc(quantidade * sizeof(int));

    if (numeros == NULL) {
        printf("Erro: sem memoria disponivel\n");
        return 1;
    }

    for (int i = 0; i < quantidade; i++) {
        numeros[i] = (i + 1) * 10;
    }

    for (int i = 0; i < quantidade; i++) {
        printf("numeros[%d] = %d\n", i, numeros[i]);
    }

    free(numeros);
    numeros = NULL;

    return 0;
}
