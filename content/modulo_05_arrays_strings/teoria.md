# Modulo 5: Arrays e strings

## Arrays

Um array guarda varios valores do MESMO tipo, em sequencia, com
tamanho fixo definido na declaracao:

```c
int notas[3] = {7, 8, 9};
```

- `notas[3]`: array chamado notas, com espaco pra 3 inteiros.
- Os indices comecam em **0**, nao em 1: `notas[0]` e o primeiro
  elemento (7), `notas[1]` e o segundo (8), `notas[2]` e o terceiro (9).
- `notas[3]` NAO existe (seria o quarto elemento) — acessar isso e um
  erro classico chamado "acesso fora dos limites" (out of bounds). C
  **nao verifica isso pra voce**: o programa pode rodar sem avisar erro
  nenhum e ler/escrever lixo de memoria. Cuidado redobrado aqui.

## Percorrendo um array com for

```c
for (int i = 0; i < 3; i++) {
    printf("%d\n", notas[i]);
}
```

Padrao muito comum: `i` comeca em 0 e vai ate `tamanho - 1` (por isso
a condicao e `i < 3`, nao `i <= 3`).

## Strings sao arrays de char

C nao tem um tipo "string" de verdade. Uma string e um array de `char`
terminado por um caractere especial invisivel chamado `\0` (le-se
"terminador nulo" ou "null terminator"):

```c
char nome[20] = "Renan";
```

Isso guarda `'R'`, `'e'`, `'n'`, `'a'`, `'n'`, `'\0'` — 6 posicoes
usadas das 20 disponiveis. O `\0` e o que diz "a string acaba aqui";
funcoes como `printf("%s", ...)` param de ler exatamente nele.

## strlen

```c
#include <string.h>
...
strlen(nome)  // devolve 5, NAO conta o \0
```

`strlen` (da biblioteca `string.h`) conta os caracteres ate o `\0`,
sem incluir ele. Devolve um tipo `size_t`; pra imprimir com `%d` e
preciso converter com `(int)strlen(nome)`.

## Exemplo completo (so leitura)

```c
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
```

Veja "Ver Simulacao Passo a Passo" pra acompanhar o for percorrendo o
array indice por indice, e a string sendo lida ate o `\0`.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui" seguindo os `// TODO`,
sem colar o exemplo acima.
