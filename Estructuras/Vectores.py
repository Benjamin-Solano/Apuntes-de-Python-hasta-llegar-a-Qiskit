# La estructura de datos lineales más sencilla, sirve para almacenar elementos de forma secuencial
# se puede acceder a cada elemento de forma inmediata si conocemos su posicion en el vector

# Un arreglo dinamico es un bloque de memoria contiguo reservado
# Posee una longitud (Cantidad de elementos guardados) y 
# capacidad (Cantidad de elementos que entran en el vector), 

# En python, una vector o list es un arreglo dinamico de referencias
# a objetos. Por lo tanto, los vectores pueden almacenar diferentes
# tipos de datos

# inicialización de arreglos dinámicos
vector = []
vector.append("Hola")
vector.append(43)
vector.append([1,2])

# Como recorrer los elementos de un vector usando ciclo for
print("\nElementos dentro del vector: ")
for i in range(len(vector)):
    print(vector[i])

# Rebanadas / Slicing o Subarreglos
# Podemos trabajar secciones especificas de un vector,
# como si hiciera zoom a un grupo de casillas en
# especifico.

numeros = [1,2,3,4,5,6,7,8,9,10]

# Los vectores van de 0 a N-1 para poder recorrerlos, por lo tanto
# decir que la posicion 0 es la inicial es lo mas acertado.
# Para visualizar una seccion especifica de un vector, necesitamos:
# nombre_vector[posicion inicial: posicion final]
print("\nRebanadas o Subarreglos")
print(numeros[1:4])  # Rango de 1 a 4 en el vector segun posicion
print(numeros[::-1]) # Imprimir el vector en reversa


# En las siguientes lineas podemos ver que podemos crear un 
# nuevo vector a partir de una seccion del vector inicial y
# modificar su contenido sin modificar el vector inicial
part = numeros[0:4]
part[0] = 999
print(numeros)
print(f"Vector aparte: {part}")

