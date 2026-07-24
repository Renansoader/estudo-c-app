# Modulo 3: if/else, switch, while, for

## Operadores de comparacao e logicos

Comparacao (resultado e sempre "verdadeiro" ou "falso"):

```
==   igual a
!=   diferente de
>    maior que
<    menor que
>=   maior ou igual
<=   menor ou igual
```

Cuidado: `=` atribui valor, `==` compara. Confundir os dois e um erro
comum (e o compilador nem sempre avisa).

Logicos, pra combinar condicoes:

```
&&   E (as duas precisam ser verdadeiras)
||   OU (pelo menos uma precisa ser verdadeira)
!    NAO (inverte verdadeiro/falso)
```

## if / else if / else

```c
if (condicao1) {
    // roda se condicao1 for verdadeira
} else if (condicao2) {
    // roda se condicao1 for falsa E condicao2 for verdadeira
} else {
    // roda se nenhuma das anteriores for verdadeira
}
```

`else if` e `else` sao opcionais. C testa de cima pra baixo e para no
primeiro bloco cuja condicao for verdadeira.

## for

```c
for (inicializacao; condicao; incremento) {
    // corpo
}
```

Exemplo: `for (int i = 1; i <= 3; i++)` significa: "crie i=1; enquanto
i <= 3 for verdadeiro, execute o corpo; ao final de cada volta, faca
i++ (i = i + 1)". A variavel `i` so existe dentro do for.

## while

```c
while (condicao) {
    // corpo, repete enquanto condicao for verdadeira
}
```

Diferente do for, o while nao tem inicializacao nem incremento
embutidos — voce controla isso manualmente dentro do corpo (senao o
loop nunca termina: loop infinito).

## switch / case / break

```c
switch (variavel) {
    case valor1:
        // roda se variavel == valor1
        break;
    case valor2:
        // roda se variavel == valor2
        break;
    default:
        // roda se nao bateu em nenhum case
}
```

**Pegadinha importante:** se voce esquecer o `break`, o C continua
executando os cases seguintes de cima pra baixo, mesmo que nao bati­am
com o valor — isso se chama "fall-through" e quase sempre e um bug, nao
uma intencao.

## Exemplo completo (so leitura)

```c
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
```

Veja "Ver Simulacao Passo a Passo" pra acompanhar cada volta do loop e
cada decisao do if/switch, uma de cada vez.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui" seguindo os `// TODO`,
sem colar o exemplo acima.
