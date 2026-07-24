#include <stdio.h>

void dobrar(int *numero) {
    *numero = *numero * 2;
}

int main(void) {
    int valor = 5;
    int *ponteiro = &valor;

    printf("Valor: %d\n", valor);
    printf("Endereco de valor: %p\n", (void *)&valor);
    printf("Valor via ponteiro (*ponteiro): %d\n", *ponteiro);

    dobrar(&valor);
    printf("Valor depois de dobrar: %d\n", valor);

    return 0;
}
