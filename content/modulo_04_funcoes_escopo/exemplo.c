#include <stdio.h>

int somar(int a, int b) {
    int resultado = a + b;
    return resultado;
}

void saudacao(char letra) {
    printf("Ola, %c!\n", letra);
}

int main(void) {
    int x = 5;
    int y = 3;

    saudacao('R');

    int total = somar(x, y);
    printf("Total: %d\n", total);

    return 0;
}
