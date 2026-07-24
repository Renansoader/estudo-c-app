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
