#include <stdio.h>

int main(void) {
    FILE *arquivo = fopen("dados.txt", "w");

    if (arquivo == NULL) {
        printf("Erro ao abrir arquivo para escrita\n");
        return 1;
    }

    fprintf(arquivo, "Ola, arquivo!\n");
    fprintf(arquivo, "Segunda linha.\n");
    fclose(arquivo);

    printf("Arquivo escrito com sucesso.\n");

    FILE *leitura = fopen("dados.txt", "r");

    if (leitura == NULL) {
        printf("Erro ao abrir arquivo para leitura\n");
        return 1;
    }

    char linha[100];
    while (fgets(linha, sizeof(linha), leitura) != NULL) {
        printf("Lido: %s", linha);
    }

    fclose(leitura);

    return 0;
}
