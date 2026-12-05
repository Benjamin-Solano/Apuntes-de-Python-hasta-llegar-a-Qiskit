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

# CRUD BÁSICO
# En estructuras de datos tenemos 4 operaciones basicas y necesarias
print("\nMETODOS CRUD")
vector2 = [1,2,3,4,5]
print(vector2)

# CREAR hace que agreguemos un elemento al vector
def create(vector, a):
    print(f"Agregado el valor {a}")
    vector.append(a) # no poner "return", dado que retorna none
create(vector2, 7)

# READ permite leer un elemento del vector en x posicion
def read(vector, pos):
    if 0 <= pos < len(vector):
        print(f"valor leido en la pos {pos}: {vector[pos]}")
        return vector[pos]
    return None

# UPDATE permite buscar y actualizar un elemento dentro del vector
def update(vector, val, pos):
    if 0 <= pos < len(vector):
        vector[pos] = val
        print(f"Vector actualizado en la pos {pos} ahora posee el valor {val}")
        return True
    return False
update(vector2,8,3)

# DELETE permite buscar y eliminar un elemento dentro del vector
def delete(vector, val):
    if val in vector:
        vector.remove(val)
        print(f"Eliminado el valor {val}")
    else:
        print(f"Valor {val} no encotrado")
delete(vector2, 2)

print(f"Vector final: {vector2}")