# Modulo 1: Primeiros passos

## Estrutura minima de um programa em C

```c
#include <stdio.h>

int main(void) {
    // seu codigo aqui
    return 0;
}
```

- `#include <stdio.h>`: pede ao compilador para incluir a biblioteca
  padrao de entrada/saida (stdio = standard input/output). Sem isso,
  `printf` nao existe.
- `int main(void)`: toda execucao comeca aqui. O `int` na frente diz
  que main devolve um numero inteiro pro sistema operacional (o
  `return 0` no final).
- `{ }`: delimitam o "corpo" da funcao — tudo que esta dentro roda em
  sequencia, de cima pra baixo.
- `;`: toda instrucao em C termina com ponto e virgula. Esquecer o `;`
  e o erro de compilacao mais comum pra quem esta comecando.

## printf: imprimir na tela

```c
printf("texto aqui\n");
```

`\n` = quebra de linha (nao aparece na tela, so move o cursor pra
linha de baixo).

Para imprimir o VALOR de uma variavel, usa-se um "especificador de
formato" dentro do texto, e a variavel depois, separada por virgula:

```c
int idade = 20;
printf("Idade: %d\n", idade);
```

- `%d` = "aqui vai um numero inteiro (int)"
- o compilador substitui `%d` pelo valor de `idade` na hora de rodar

## Comentarios

```c
// comentario de uma linha

/* comentario
   de varias linhas */
```

Comentarios sao ignorados pelo compilador — servem so pra humanos lerem.

## Exemplo completo (so leitura)

```c
#include <stdio.h>

int main(void) {
    int idade = 20;
    printf("Idade atual: %d\n", idade);

    idade = idade + 1;
    printf("Depois do aniversario: %d\n", idade);

    return 0;
}
```

Esse exemplo declara uma variavel, muda o valor dela, e imprime o
resultado. Veja "Ver Simulacao Passo a Passo" pra entender exatamente
quando o valor da variavel muda.

## Exercicio deste modulo

Sua vez: complete o esqueleto em "Escreva seu codigo aqui" (os
comentarios `// TODO` dizem o que fazer em cada linha) sem colar o
exemplo acima. Depois clique em "Compilar e Rodar".
