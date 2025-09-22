#include <stdio.h>

int calcularQuadrado(int num) {
    return num * num;
}

int calcularFatorial(int num) {
    if (num < 0) return -1;
    if (num <= 1) return 1;
    
    int resultado = 1;
    for (int i = 2; i <= num; i++) {
        resultado *= i;
    }
    return resultado;
}

int main() {
    int opcao, numero, resultado;
    
    do {
        printf("\n=== MENU ===\n");
        printf("1. Calcular o quadrado de um número\n");
        printf("2. Calcular o fatorial de um número\n");
        printf("3. Sair do programa\n");
        printf("Escolha uma opção: ");
        scanf("%d", &opcao);
        
        switch(opcao) {
            case 1:
                printf("Digite um número: ");
                scanf("%d", &numero);
                resultado = calcularQuadrado(numero);
                printf("O quadrado de %d é: %d\n", numero, resultado);
                break;
                
            case 2:
                printf("Digite um número: ");
                scanf("%d", &numero);
                resultado = calcularFatorial(numero);
                if (resultado == -1) {
                    printf("Erro: não é possível calcular fatorial de número negativo\n");
                } else {
                    printf("O fatorial de %d é: %d\n", numero, resultado);
                }
                break;
                
            case 3:
                printf("Saindo do programa...\n");
                break;
                
            default:
                printf("Opção inválida! Tente novamente.\n");
                break;
        }
    } while(opcao != 3);
    
    return 0;
}