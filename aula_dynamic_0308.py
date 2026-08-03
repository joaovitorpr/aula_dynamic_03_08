#Utilizando estruturas de recursão
def fatorial(n):
    #Caso base
    if n == 0:
        return 1
    #Passo recursivo
    return n * fatorial(n-1) #Ate o elemento dado n for igual a zero. A função vai retornar (n * (n - 1) sendo n = 5
print(fatorial(5)) #Saída 120

#Utilizando estruturas de repetição
#É uma forma mais rápida de realizar o fatorial
def fatorial_it(n):
    resultado = 1
    for i in range(1, n+1):
        resultado *= i
    return resultado
print(fatorial_it(5))
