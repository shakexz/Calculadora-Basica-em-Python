# Função para somar dois números
def somar(a, b):
    return a + b

# Função para subtrair dois números
def subtrair(a, b):
    return a - b

# Função para multiplicar dois números
def multiplicar(a, b):
    return a * b

# Função para dividir dois números
def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Erro: Divisão por zero"

# Função principal para executar a calculadora
def main():
    print("Calculadora")
    continuar = True
    while continuar:
        print("Escolha uma operação:")
        print("1. Somar")
        print("2. Subtrair")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Sair")

        escolha = input("Digite o número da operação (1/2/3/4/5): ")

        if escolha == '5':
            continuar = False
            print("Saindo da calculadora.")
        elif escolha in ['1', '2', '3', '4']:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))

            if escolha == '1':
                resultado = somar(num1, num2)
                print(f"Resultado: {num1} + {num2} = {resultado}")
            elif escolha == '2':
                resultado = subtrair(num1, num2)
                print(f"Resultado: {num1} - {num2} = {resultado}")
            elif escolha == '3':
                resultado = multiplicar(num1, num2)
                print(f"Resultado: {num1} * {num2} = {resultado}")
            elif escolha == '4':
                resultado = dividir(num1, num2)
                print(f"Resultado: {num1} / {num2} = {resultado}")
        else:
            print("Opção inválida")

if __name__ == "__main__":
    main()

