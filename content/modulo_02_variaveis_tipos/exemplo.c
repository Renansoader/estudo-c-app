#include <stdio.h>

int main(void) {
    int idade = 25;
    float altura = 1.75;
    char inicial = 'R';

    int soma = 10 + 3;
    int resto = 10 % 3;
    int divisao_inteira = 10 / 3;
    float divisao_decimal = 10.0 / 3.0;

    printf("Idade: %d\n", idade);
    printf("Altura: %.2f\n", altura);
    printf("Inicial: %c\n", inicial);
    printf("Soma: %d\n", soma);
    printf("Resto: %d\n", resto);
    printf("Divisao inteira (10/3): %d\n", divisao_inteira);
    printf("Divisao decimal (10.0/3.0): %.2f\n", divisao_decimal);

    return 0;
}
