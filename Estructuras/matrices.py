

def imprimirMatriz(m):
    for fila in m:
        for elemento in fila:
            print(elemento, end=" ")
        print()

def multiplicar_escalar(matriz, escalar):
    nueva_matriz = []
    for fila in matriz:
        nueva_fila = []
        for elemento in fila:
            nueva_fila.append(escalar * elemento)
        nueva_matriz.append(nueva_fila)
    return nueva_matriz

matriz = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

escalar = int(input("Ingrese el valor del escalar: "))

imprimirMatriz(multiplicar_escalar(matriz,escalar))