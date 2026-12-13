# a) Especifique uma função que dada uma string e uma substring não vazia,
#    calcula  o número de vezes em que a substring aparece na string, sem que haja sobreposição de substrings:

def strCount(s, subs):
    contador=0
    while len(s)>= len(subs):
        if s[:len(subs)]==subs:
            contador += 1
            s=s[len(subs):]
        else:
            s=s[1:]
    return contador

# b) Especifique uma função que recebe uma lista de números inteiros positivos
#    e devolve o menor produto que for possível calcular multiplicando os 3 menores inteiros da lista:

def produtoM3(lista):
    ordenada=lista.copy()
    ordenada.sort()
    return ordenada[0]* ordenada[1]* ordenada[2]


# c) Especifique uma função que dado um número inteiro positivo,
#    repetidamente adiciona os seus dígitos até obter apenas um dígito que é retornado como resultado:

def reduxInt(n):
    while n>= 10:
        soma=0
        while n > 0:                                          
            soma += n % 10                                    
            n= n // 10                                       
        n=soma                                               
    return n

# d) Especifique uma função que recebe duas strings, `string1` e `string2`, e devolve
# o índice da primeira ocorrência de `string2` em `string1`, caso não ocorra nenhuma vez a função deverá retornar `-1`:

def myIndexOf(s1, s2):
    for i in range(len(s1)-len(s2) + 1):
        if s1[i:i + len(s2)]== s2:
            return i
    return -1