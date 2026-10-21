import random

def menu():
    print("""(1) Criar Lista 
(2) Ler Lista
(3) Soma
(4) Média
(5) Maior
(6) Menor
(7) estaOrdenada por ordem crescente
(8) estaOrdenada por ordem decrescente
(9) Procura um elemento
(0) Sair""")

def criarlista():
    n=int(input("quantos elementos terá a lista?"))
    l0=[]
    while n > len(l0): 
        l0.append(random.randint(1, 100))
    return l0
         
def lerlista():
    n=int(input("quantos elementos terá a lista?"))
    l0=[]
    i= 1
    while n > len(l0):
        x= int(input("introduza o " + str(i) + "º elemento: "))
        l0.append(x)
        i= i + 1
    return l0

def soma(l0):
    total= 0
    for x in l0:
        total= total + x
    return total

def media(l0):
    return soma(l0) / len(l0)

def maior(l0):
    l0ord= l0.copy()
    l0ord.sort()
    return l0ord[-1]

def menor(l0):
    l0ord= l0.copy()
    l0ord.sort()
    return l0ord[0]

def crescente(l0):
    l0ord= l0.copy()
    l0ord.sort()
    return l0== l0ord

def decrescente(l0):
    l0ord= l0.copy()
    l0ord.sort()
    l0ord.reverse()
    return l0== l0ord

def procura(l0, x):
    if x in l0:
        return l0.index(x)
    return -1



l1= []
esc = ""
while esc != "0":
    menu()
    esc = input("escolha a opção: ")

    if esc == "1":
        l1 = criarlista()
        print("lista:", l1)
    elif esc == "2":
        l1 = lerlista()
        print("lista:", l1)
    elif esc == "0":
        print("Aplicação terminada. Lista guardada:", l1)
    elif esc in ["3", "4", "5", "6", "7", "8", "9"]:
        if len(l1) == 0:
            print("cria uma lista primeiro com a opção 1 ou 2")
        elif esc == "3":
            print("soma:", soma(l1))
        elif esc == "4":
            print("média:", media(l1))
        elif esc == "5":
            print("maior:", maior(l1))
        elif esc == "6":
            print("menor:", menor(l1))
        elif esc == "7":
            if crescente(l1):
                print("sim")
            else:
                print("não")
        elif esc == "8":
            if decrescente(l1):
                print("sim")
            else:
                print("não")
        else:
            x = int(input("que elemento procuras? "))
            print("posição:", procura(l1, x))