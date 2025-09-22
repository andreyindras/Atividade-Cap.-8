def calcular_quadrado(num):
    return num * num

def calcular_fatorial(num):
    if num < 0:
        return None
    if num <= 1:
        return 1
    
    resultado = 1
    for i in range(2, num + 1):
        resultado *= i
    return resultado

def main():
    while True:
        print("\n=== MENU ===")
        print("1. Calcular o quadrado de um número")
        print("2. Calcular o fatorial de um número")
        print("3. Sair do programa")
        
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Por favor, digite um número válido!")
            continue
        
        if opcao == 1:
            try:
                numero = int(input("Digite um número: "))
                resultado = calcular_quadrado(numero)
                print(f"O quadrado de {numero} é: {resultado}")
            except ValueError:
                print("Por favor, digite um número válido!")
                
        elif opcao == 2:
            try:
                numero = int(input("Digite um número: "))
                resultado = calcular_fatorial(numero)
                if resultado is None:
                    print("Erro: não é possível calcular fatorial de número negativo")
                else:
                    print(f"O fatorial de {numero} é: {resultado}")
            except ValueError:
                print("Por favor, digite um número válido!")
                
        elif opcao == 3:
            print("Saindo do programa...")
            break
            
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()