def calculadora(num1, num2, operador):
    if operador == '+':
        return num1 + num2
    elif operador == '-':
        return num1 - num2
    elif operador == '*':
        return num1 * num2
    elif operador == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Erro: divisão por zero!"
    else:
        return "Operador inválido!"

print("=== CALCULADORA ===")
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
op = input("Digite o operador (+, -, *, /): ")

resultado = calculadora(a, b, op)
print("Resultado:", resultado)

def mostrar_tabuada(numero):
    print(f"\nTabuada de {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

print("\n=== TABUADA ===")
n = int(input("Digite um número inteiro: "))
mostrar_tabuada(n)