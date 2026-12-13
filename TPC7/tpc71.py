# a) Lista formada pelos elementos que não são comuns às duas listas:
lista1 = [1, 2, 3, 4, 5]
lista2 = [4, 5, 6, 7, 8]
naocomuns= [n for n in lista1 if n not in lista2]

# b) Lista formada pelas palavras do texto compostas por mais de 3 letras:
texto = """Vivia há já não poucos anos algures num concelho do Ribatejo
um pequeno lavrador e negociante de gado chamado Manuel Peres Vigário"""

mais3letras= [palavra for palavra in texto.split() if len(palavra)>3]

# c) Pares `(índice, valor)` com os valores da lista
lista = ['anaconda', 'burro', 'cavalo', 'macaco']

pares= [ [(i + 1, lista[i]) for i in range(len(lista))]] 





