# Modulo 4: Funcoes e escopo

## Anatomia de uma funcao

```c
tipo_de_retorno nome_da_funcao(tipo parametro1, tipo parametro2) {
    // corpo
    return valor; // so se tipo_de_retorno nao for void
}
```

- `tipo_de_retorno`: o que a funcao devolve (`int`, `float`, `char`...)
  ou `void` se ela nao devolve nada.
- Parametros: variaveis que a funcao recebe de quem a chamou, entre
  parenteses. Podem ser zero, um ou varios.
- `return`: devolve um valor e ENCERRA a funcao imediatamente (codigo
  depois do return, dentro da mesma funcao, nao roda).

Em C, ao contrario de Python/JavaScript, toda funcao (exceto `main`,
por convencao especial) precisa ser declarada ANTES de ser usada — por
isso costuma-se escrever as funcoes acima de `main`.

## Chamando uma funcao

```c
int total = somar(5, 3);
```

Quando `somar(5, 3)` e chamado, a execucao "pula" pra dentro do corpo
de `somar`, roda tudo ali, e quando encontra `return`, volta pro ponto
exato de onde foi chamada, trazendo o valor devolvido.

## Parametros sao copias (passagem por valor)

```c
int somar(int a, int b) {
    a = a + 100;  // isso NAO afeta a variavel original passada na chamada
    return a + b;
}
```

Quando voce chama `somar(x, y)`, os valores de `x` e `y` sao COPIADOS
para `a` e `b`. Mudar `a` dentro da funcao nao muda `x` la fora. (Mais
pra frente, no modulo de ponteiros, voce vai ver como fazer uma funcao
alterar o valor original.)

## Escopo (scope)

Escopo e "onde uma variavel existe e pode ser usada". Em C, uma
variavel declarada dentro de uma funcao (incluindo os parametros) so
existe DENTRO daquela funcao — ninguem de fora enxerga, e ela some
assim que a funcao termina.

```c
int somar(int a, int b) {
    int resultado = a + b; // resultado so existe aqui dentro
    return resultado;
}

int main(void) {
    printf("%d", resultado); // ERRO: resultado nao existe aqui
}
```

Cada funcao tem seu proprio "espaco" de variaveis, mesmo que usem
nomes iguais aos de outras funcoes.

## Exemplo completo (so leitura)

```c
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
```

Veja "Ver Simulacao Passo a Passo" pra acompanhar a execucao "pulando"
entre main e as outras funcoes.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui" seguindo os `// TODO`,
sem colar o exemplo acima.
