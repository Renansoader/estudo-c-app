#include <stdio.h>

int main(void) {
    int numero = -3;

    if (numero > 0) {
        printf("Numero positivo\n");
    } else if (numero < 0) {
        printf("Numero negativo\n");
    } else {
        printf("Numero e zero\n");
    }

    for (int i = 1; i <= 3; i++) {
        printf("Contando: %d\n", i);
    }

    int contador = 2;
    while (contador > 0) {
        printf("Regressiva: %d\n", contador);
        contador = contador - 1;
    }

    int dia = 3;
    switch (dia) {
        case 1:
            printf("Segunda-feira\n");
            break;
        case 2:
            printf("Terca-feira\n");
            break;
        case 3:
            printf("Quarta-feira\n");
            break;
        default:
            printf("Outro dia\n");
    }

    return 0;
}
