#Fatorial usando recursão
'''
def fatorial_recursao(n):
    #Caso base
    if n == 0:
        return 1
    return n * fatorial_recursao(n - 1)

print(fatorial_recursao(10))
'''
################################################
'''
def fatorial(n):
    if n == 0 or n == 1:
        return 1 #Caso base
    else:
        # Chamada recursiva
        return n * fatorial(n - 1)
        # realiza o calculo do fatorial para multiplicar com o valor n. Até chegar no caso base (EXP: 0).

print(fatorial(9))
'''
###################################################
'''
#Fatorial com iteração/repetição
def fatorial_iteracao(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado
print(fatorial_iteracao(5))
'''
###################################################

#Fibonacci Recursão e Iteração
#Iteração
def fib_iteracao(n):
    if n <= 1:
        return 0
    a, b = 0, 1
    for _ in range(2, n  + 1):
        a, b = b, a + b
    return b
print(fib_iteracao(6)) #Saída 8

#Recursão
def fib_recursao(n):
    #casos base
    if n <= 1:
        return n
    #Passo recursivo
    return fib_recursao(n - 1) + fib_recursao(n - 2)
print(fib_recursao(10))


