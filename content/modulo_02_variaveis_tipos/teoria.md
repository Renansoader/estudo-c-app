# Modulo 2: Variaveis, tipos e operadores

## Tipos primitivos

Em C, toda variavel tem um tipo fixo, declarado na hora da criacao. Os
mais usados no comeco:

| Tipo    | Guarda                          | Exemplo         |
|---------|----------------------------------|-----------------|
| `int`   | numero inteiro (sem casas decimais) | `int x = 5;` |
| `float` | numero com casas decimais (precisao menor) | `float y = 3.14;` |
| `double`| numero com casas decimais (precisao maior) | `double y = 3.14;` |
| `char`  | um unico caractere (entre aspas simples) | `char c = 'A';` |

Diferente de Python, voce nao pode trocar o tipo de uma variavel depois
de criada, e nao existe "adivinhar o tipo" — voce declara explicitamente.

## Especificadores de formato no printf

Cada tipo tem seu "codigo" pra aparecer dentro de um printf:

- `%d` = int
- `%f` = float ou double (por padrao mostra 6 casas decimais; use `%.2f` pra mostrar so 2)
- `%c` = char

```c
int idade = 25;
printf("%d\n", idade);       // 25

float altura = 1.75;
printf("%.2f\n", altura);    // 1.75

char inicial = 'R';
printf("%c\n", inicial);     // R
```

## Operadores aritmeticos

`+` `-` `*` `/` `%`

O `%` (modulo) devolve o RESTO de uma divisao: `10 % 3` = 1 (porque 10
dividido por 3 da 3, com resto 1).

## Pegadinha importante: divisao entre inteiros

```c
int a = 10 / 3;        // resultado: 3  (a parte decimal e DESCARTADA)
float b = 10.0 / 3.0;  // resultado: 3.333333...
```

Se os dois numeros envolvidos na divisao forem `int`, o C faz "divisao
inteira" e joga fora tudo depois da virgula — nao arredonda, apenas
trunca. Pra ter resultado com casas decimais, pelo menos um dos dois
numeros precisa ser `float` ou `double` (por isso `10.0` e nao `10`).

Esse e um dos erros mais comuns de quem esta comecando em C: esperar
resultado decimal e receber um inteiro truncado.

## Exemplo completo (so leitura)

```c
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
```

Veja "Ver Simulacao Passo a Passo" pra acompanhar cada variavel sendo
criada e cada divisao sendo calculada.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui": declare cada
variavel e cada printf pedido nos comentarios `// TODO`, sem colar o
exemplo acima. Preste atencao especial na divisao inteira vs decimal.
