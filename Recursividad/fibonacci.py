# El objetivo es replicar la recursividad usando la formula de fibonacci
# en este caso existen dos o mas llamadas de la funcion en el mismo nivel

def fib(n):
    if n < 2:
        return n
    else: 
        return fib(n-1) + fib(n-2)

print(fib(6))
print(fib(3))