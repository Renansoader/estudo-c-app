# Modulo 8: Memoria dinamica (malloc/free)

## Stack vs Heap

Ate agora, toda variavel que voce criou (`int x = 5;`) ficou numa area
de memoria chamada **stack**: automatica, rapida, mas com tamanho fixo
decidido em tempo de COMPILACAO, e some assim que a funcao termina.

Existe uma segunda area, o **heap**: memoria que voce pede
manualmente, EM TEMPO DE EXECUCAO (runtime), com o tamanho que
precisar naquele momento, e que continua existindo ate voce
explicitamente devolver ela. E pra isso que serve `malloc`.

Quando usar heap: quando voce nao sabe o tamanho de algo em tempo de
compilacao (ex: quantidade de itens depende do que o usuario digitar),
ou quando precisa que os dados sobrevivam alem da funcao que os criou.

## malloc: pedindo memoria

```c
int *numeros = malloc(quantidade * sizeof(int));
```

- `sizeof(int)` = quantos bytes um int ocupa (normalmente 4).
- `malloc(quantidade * sizeof(int))` pede espaco pra guardar
  `quantidade` inteiros, e devolve um PONTEIRO pro inicio desse espaco.
- **Sempre verifique se malloc falhou:**

```c
if (numeros == NULL) {
    printf("Erro: sem memoria disponivel\n");
    return 1;
}
```

Se o sistema nao conseguir liberar a memoria pedida, `malloc` devolve
`NULL` em vez de um endereco valido. Usar um ponteiro NULL como se
fosse um array de verdade quebra o programa.

## Usando a memoria alocada

Um ponteiro de malloc se comporta como um array normal:

```c
numeros[0] = 10;
printf("%d", numeros[0]);
```

Mas atencao: a memoria recem-alocada NAO vem zerada — ela tem "lixo"
(valores indefinidos) ate voce preencher.

## free: devolvendo a memoria

```c
free(numeros);
numeros = NULL;
```

Toda memoria pedida com `malloc` precisa ser devolvida com `free`
quando voce nao precisar mais dela. Esquecer isso se chama **memory
leak** (vazamento de memoria): o programa vai consumindo cada vez mais
memoria do computador sem nunca devolver.

Depois do `free`, e boa pratica zerar o ponteiro pra `NULL`. Usar um
ponteiro depois do `free` sem zera-lo (chamado "use after free" ou
"dangling pointer") e um dos bugs mais perigosos de C — o programa pode
ate parecer funcionar as vezes, e falhar em outras, de forma
imprevisivel.

## Exemplo completo (so leitura)

```c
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
```

Veja "Ver Simulacao Passo a Passo" pra acompanhar a alocacao, o
preenchimento, e a liberacao da memoria, passo a passo.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui" seguindo os `// TODO`,
sem colar o exemplo acima.
