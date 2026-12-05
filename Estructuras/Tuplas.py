# Las tuplas son conjuntos de datos secuenciales que funcionan igual que las listas / vectores
# con la diferencia que las tuplas son inmutables, no se pueden modificar sus valores, solo
# iterarlos

# Sin embargo, se pueden convertir las listas en tuplas y viceversa por medio de las respectivas
# funciones como tuple y list

# Creacion de tuplas
tupla = (1,2,3,4,5) # Esta es una tupla vacia, no se usan corchetes como en las listas
print(f"\nTupla:          {tupla}")

# Se pueden agregar elementos a las tuplas?
# No, son inmutables, solo se puede agregar en las listas
# Pero podemos convertir la tupla en una lista, agregar, y luego
# volver a convertir en tupla
tupla = list(tupla)
tupla.append(6)
print(f"Tupla a vector: {tupla}")

tupla = tuple(tupla)
print(f"Vector a tupla: {tupla}")

# Como recorrer tuplas
print(f"\nRecorriendo Tuplas: ")

for i in range(len(tupla)):
    print(f"Pos {i}: {tupla[i]}")