def processar_lista(numeros):

    print("Processando lista:", numeros)
    
    for numero in numeros:
 
        if numero == 0:
            print(f"Encontrado 0, parando execução.")
            break
        
        if numero < 0:
            print(f"Pulando número negativo: {numero}")
            continue

        if numero % 2 == 0:
            resultado = numero * 2
            print(f"Primeiro número par encontrado: {numero}")
            print(f"Retornando o dobro: {resultado}")
            return resultado
        
        print(f"Processando número ímpar: {numero}")
    
    print("Nenhum número par foi encontrado antes do fim da lista")
    return None

def main():

    lista1 = [1, 3, -2, 4, 0, 6]
    print("=== Teste 1 ===")
    resultado1 = processar_lista(lista1)
    print(f"Resultado: {resultado1}\n")
    
    lista2 = [0, 2, 4, 6]
    print("=== Teste 2 ===")
    resultado2 = processar_lista(lista2)
    print(f"Resultado: {resultado2}\n")
    
    lista3 = [1, 3, -1, 5, 7]
    print("=== Teste 3 ===")
    resultado3 = processar_lista(lista3)
    print(f"Resultado: {resultado3}\n")
    
    lista4 = [-1, -3, -5, 8, 0]
    print("=== Teste 4 ===")
    resultado4 = processar_lista(lista4)
    print(f"Resultado: {resultado4}\n")

if __name__ == "__main__":
    main()