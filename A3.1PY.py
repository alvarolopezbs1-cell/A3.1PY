N = int(input("Ingrese el tamaño del arreglo (N): "))
arreglo = []

# Lectura de los elementos
for i in range(N):
    num = int(input(f"Ingrese el elemento [{i}]: "))
    arreglo.append(num)

# Impresión de los elementos
print("\nLos valores del arreglo son:")
for num in arreglo:
    print(num, end=" ")
print()