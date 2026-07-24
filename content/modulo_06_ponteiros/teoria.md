# Modulo 6: Ponteiros

Ponteiro e o topico que mais assusta quem esta comecando em C. A ideia
central, sem enrolacao: **um ponteiro e uma variavel que guarda um
endereco de memoria, em vez de guardar um valor comum.**

## Toda variavel mora em algum endereco

Quando voce escreve `int valor = 5;`, o computador reserva um pedaco
de memoria (uma "casa"), guarda o numero 5 ali, e essa casa tem um
endereco (tipo um numero de CEP). Voce normalmente nao precisa pensar
nisso — ate precisar.

## & (endereco de) e * (dereferencia / ponteiro)

O simbolo `*` e `&` tem DOIS usos diferentes em C, dependendo do
contexto — isso confunde muita gente:

**Na declaracao**, `*` diz "esta variavel e um ponteiro":
```c
int *ponteiro;   // ponteiro guarda um endereco de um int
```

**Numa expressao**, `&` pega o endereco de uma variavel:
```c
ponteiro = &valor;   // ponteiro agora guarda o endereco de valor
```

**Numa expressao**, `*` na frente de um ponteiro "vai ate aquele
endereco e pega/altera o valor que esta la" (chamado dereferenciar):
```c
printf("%d", *ponteiro);   // le o valor guardado no endereco
*ponteiro = 10;            // ESCREVE 10 naquele endereco
```

## %p: formato pra imprimir endereco

```c
printf("%p\n", (void *)&valor);
```

O endereco impresso e um numero real de memoria, mas ele MUDA a cada
execucao do programa — o sistema operacional decide onde colocar cada
programa na memoria. Isso e normal: nao existe "endereco fixo" pra
decorar.

## Por que ponteiro importa: funcao alterando o valor original

No modulo de funcoes, voce viu que parametros normais sao COPIAS — a
funcao nao consegue alterar a variavel original de quem chamou. Com
ponteiro, a funcao recebe o ENDERECO, entao ela pode alterar o valor
original de verdade:

```c
void dobrar(int *numero) {
    *numero = *numero * 2;  // altera o valor no endereco recebido
}
...
dobrar(&valor);  // passa o ENDERECO de valor, nao uma copia
```

Depois dessa chamada, `valor` la fora realmente mudou. Essa e a
diferenca pratica entre passar por valor (copia) e passar por
ponteiro (endereco).

## Exemplo completo (so leitura)

```c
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
```

Veja "Ver Simulacao Passo a Passo" pra acompanhar quando o ponteiro
guarda o endereco, e o momento exato em que dobrar altera o valor
original atraves dele.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui" seguindo os `// TODO`,
sem colar o exemplo acima.
