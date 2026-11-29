# El objetivo es recrear la recursividad por medio de la operacion
# factorial, primero hay que definir la operacion base, luego 
# la recursiva

def factorial_recursivo(n):
    if n <= 2: # Condicion base
        return n
    return factorial_recursivo(n-1) * n

print(factorial_recursivo(6))

