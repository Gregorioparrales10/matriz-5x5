matriz = [[0 for _ in range(5)] for _ in range(5)]

print("Ingrese 25 valores numéricos:")

for fila in range(5):
    for columna in range(5):
        valor = int(input(f"Valor en posición [{fila},{columna}]: "))
        matriz[fila][columna] = valor

print("\nContenido de la matriz (5x5):")
for fila in matriz:
    for valor in fila:
        print(valor, end="\t")
    print()  
