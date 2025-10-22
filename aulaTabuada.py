#01 - Tabuada

def mostrar_tabuada(numero):
    print(f"\nTabuada de {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

print("\n=== TABUADA ===")
n = int(input("Digite um número inteiro: "))
mostrar_tabuada(n)