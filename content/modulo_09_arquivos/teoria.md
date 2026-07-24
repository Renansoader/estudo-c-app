# Modulo 9: Arquivos (leitura e escrita)

## FILE* e fopen

Pra trabalhar com arquivos em C, voce usa um ponteiro especial do tipo
`FILE *`, que representa a conexao aberta com o arquivo:

```c
FILE *arquivo = fopen("dados.txt", "w");
```

`fopen` recebe o nome do arquivo e um MODO:

| Modo | Significado |
|------|-------------|
| `"w"` | write — escrita. Cria o arquivo se nao existir; APAGA o conteudo se ja existir. |
| `"r"` | read — leitura. O arquivo precisa existir, senao fopen falha. |
| `"a"` | append — escrita no FINAL do arquivo, sem apagar o que ja tinha. |

`fopen` devolve `NULL` se nao conseguir abrir (arquivo nao existe no
modo leitura, sem permissao, disco cheio, etc). **Sempre verifique:**

```c
if (arquivo == NULL) {
    printf("Erro ao abrir arquivo\n");
    return 1;
}
```

## Escrevendo: fprintf

```c
fprintf(arquivo, "Ola, arquivo!\n");
```

Funciona exatamente como `printf`, mas o primeiro argumento diz PRA
ONDE escrever (o arquivo, em vez da tela).

## Lendo: fgets

```c
char linha[100];
while (fgets(linha, sizeof(linha), leitura) != NULL) {
    printf("Lido: %s", linha);
}
```

`fgets` le uma linha inteira do arquivo (ate `\n` ou ate acabar o
arquivo) e guarda no buffer `linha`. Quando o arquivo acaba (EOF — end
of file), `fgets` devolve `NULL`, o que e usado como condicao pra parar
o loop: "continue lendo enquanto tiver linha".

## fclose: sempre feche o que voce abriu

```c
fclose(arquivo);
```

Fechar o arquivo garante que tudo que foi escrito realmente vai pro
disco (o sistema operacional costuma guardar escritas num buffer
temporario antes de gravar de verdade) e libera o recurso. Regra
pratica: pra cada `fopen` bem-sucedido, deve existir um `fclose`
correspondente — a mesma logica de `malloc`/`free` do modulo anterior.

## Exemplo completo (so leitura)

```c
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
```

Esse exemplo primeiro ESCREVE um arquivo, fecha, e depois ABRE DE NOVO
pra LER o que acabou de escrever — o arquivo `dados.txt` vai aparecer
na mesma pasta onde o programa roda. Veja "Ver Simulacao Passo a Passo"
pra acompanhar a escrita e a leitura, linha por linha.

## Exercicio deste modulo

Complete o esqueleto em "Escreva seu codigo aqui" seguindo os `// TODO`,
sem colar o exemplo acima.
