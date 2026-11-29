# Ahora para comprobar la recursividad en un nivel mas alto, se hará
# uso de un algoritmo llamado merge sort para reordenar de forma ascendente
# un vector


# VECTOR DESORDENADO
x = [3,5,2,6,7,14,22,1,5]

# Esta funcion se encarga mayormente de dividir 
# hasta el valor atomico el vector, para que al
# final se haga el llamado al merge() que compara
# y combina de forma ascendente
def mergeSort(x):
    if len(x) <= 1:
        return x
    mid = len(x)//2
    left = mergeSort(x[:mid])
    right= mergeSort(x[mid:])
    return merge(left, right)


def merge(left, right):
    out = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]

print(mergeSort(x))