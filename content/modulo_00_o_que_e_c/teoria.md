# Modulo 0: O que e C e como compilar

## O que e C

C e uma linguagem de programacao criada em 1972. Ela e "de baixo nivel"
comparada a linguagens como Python ou JavaScript: voce controla memoria
diretamente, nao existe coletor de lixo automatico, e o codigo vira
instrucoes de maquina bem proximas do que o processador realmente executa.

Por isso C e usada em sistemas operacionais, drivers, firmware, e e a
base de quase tudo: entender C ajuda a entender como computadores
funcionam por baixo dos panos.

## Compilado, nao interpretado

Python roda linha por linha, na hora (interpretado). C e diferente:
antes de rodar, existe uma etapa chamada COMPILACAO, que traduz seu
codigo-fonte (texto que voce escreve) em um arquivo executavel (.exe
no Windows) que o processador entende diretamente.

Fluxo:

```
codigo.c  --[compilador gcc]-->  codigo.exe  --[voce roda]--> saida na tela
```

Isso significa: se o codigo tiver erro de sintaxe, o compilador AVISA
antes de rodar (erro de compilacao). Se o codigo compilar mas fizer
algo errado durante a execucao, isso e um erro de runtime (em tempo de
execucao) — o compilador nao pega esse tipo de erro.

## O compilador: gcc

Neste app usamos o `gcc` (GNU Compiler Collection), ja instalado na sua
maquina. Comando basico no terminal:

```
gcc arquivo.c -o arquivo.exe
```

- `arquivo.c` = codigo fonte
- `-o arquivo.exe` = nome do executavel gerado
- depois disso, roda com `./arquivo.exe` (Git Bash) ou `arquivo.exe`

Este app faz isso automaticamente quando voce clica em "Compilar e
Rodar" — mas e importante saber o que acontece por tras.

## Exemplo completo (so leitura)

Este e o classico primeiro programa em C, ja pronto e funcionando:

```c
#include <stdio.h>

int main(void) {
    printf("Ola, mundo!\n");
    printf("Este e meu primeiro programa em C.\n");
    return 0;
}
```

Clique em "Ver Simulacao Passo a Passo" para entender, linha por linha,
o que esse codigo faz internamente.

## Exercicio deste modulo

Agora e sua vez de ESCREVER. O campo "Escreva seu codigo aqui" ao lado
tem um esqueleto com comentarios `// TODO`. Complete o codigo ali (sem
olhar o exemplo, tente de cabeca primeiro) e clique em "Compilar e
Rodar" para testar o que voce escreveu.
