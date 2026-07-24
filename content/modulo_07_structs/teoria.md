# Modulo 7: Structs

## O que e uma struct

Uma struct agrupa varios campos (de tipos diferentes) num pacote so,
com um nome proprio. Util quando varias informacoes andam sempre
juntas — por exemplo, os dados de uma pessoa:

```c
typedef struct {
    char nome[20];
    int idade;
} Pessoa;
```

- `typedef struct { ... } Pessoa;` cria um novo tipo chamado `Pessoa`,
  que tem dois campos: `nome` (array de char) e `idade` (int).
- Depois disso, `Pessoa` funciona como qualquer outro tipo (`int`,
  `float`...): voce pode declarar variaveis desse tipo.

## Criando e acessando uma struct

```c
Pessoa aluno = {"Renan", 20};   // inicializa nome e idade de uma vez

printf("%s", aluno.nome);   // acessa o campo nome
printf("%d", aluno.idade);  // acessa o campo idade
```

O ponto (`.`) acessa um campo quando voce tem a struct diretamente (nao
um ponteiro pra ela).

## Struct com ponteiro: -> em vez de .

Quando voce tem um PONTEIRO pra struct (nao a struct em si), o acesso
muda de `.` pra `->`:

```c
void aniversario(Pessoa *p) {
    p->idade = p->idade + 1;   // equivale a (*p).idade = (*p).idade + 1
}
```

`p->idade` e um atalho pra "va no endereco guardado em p, e acesse o
campo idade de la". Isso e usado o tempo todo quando voce passa uma
struct por ponteiro pra uma funcao — e por que passar por ponteiro?
Pelo mesmo motivo do modulo de ponteiros: passar a struct inteira por
valor faria uma COPIA de todos os campos; passar o endereco permite
que a funcao altere a struct original de verdade, e evita copiar dados
grandes sem necessidade.

## Exemplo completo (so leitura)

```c
#include <stdio.h>

typedef struct {
    char nome[20];
    int idade;
} Pessoa;

void aniversario(Pessoa *p) {
    p->idade = p->idade + 1;
}

int main(void) {
    Pessoa aluno = {"Renan", 20};

    printf("Nome: %s\n", aluno.nome);
    printf("Idade: %d\n", aluno.idade);

    aniversario(&aluno);
    printf("Idade depois do aniversario: %d\n", aluno.idade);

    return 0;
}
```

Veja "Ver Simulacao Passo a Passo" pra acompanhar o campo idade sendo
alterado atraves do ponteiro dentro de aniversario.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui" seguindo os `// TODO`,
sem colar o exemplo acima.
