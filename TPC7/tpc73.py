# A Rede Social

# Considere que a informação sobre uma rede social está armazenada numa lista de dicionários.
#Cada dicionário, correspondente a um _post_ e tem chaves `id`, `conteudo`, `autor`, `dataCriacao` e `comentarios`.
#Por sua vez, `comentarios` é uma lista de dicionários com chaves `comentario` e `autor`.


# a) `quantosPost`, que indica quantos posts estão registados:

def quantosPost(redeSocial):
    return len(redeSocial)

# b) `postsAutor`, que devolve a lista de posts de um determinado autor:

def postsAutor(redeSocial, autor):
    listaautor= []
    for post in redeSocial:
        if autor in post["autor"]:
            listaautor.append(post)
    return listaautor

# c) `autores`, que devolve a lista de autores de posts ordenada alfabeticamente:

def autores(redeSocial):
    listaautores=[]
    for post in redeSocial:
        if post["autor"] not in listaautores:
            listaautores.append(post["autor"])
    listaautores.sort()
    return listaautores

# d) `insPost`, que acrescenta um novo post à rede social a partir dos parâmetros recebidos e devolve a nova rede social. 
#O campo `id` devrá ser calculado a partir dos já existentes, por exemplo, se a rede tiver posts com id `p1`, `p2` e `p3`, o novo `id` deverá ser `p4`.

def insPost(redeSocial, conteudo, autor, dataCriacao, comentarios):
    ultimo= redeSocial[-1]["id"]
    novoid= "p" + str(int(ultimo[1:]) + 1)
    novopost= {"id": novoid, "conteudo": conteudo, "autor": autor, "dataCriacao": dataCriacao, "comentarios": comentarios}
    redeSocial.append(novopost)
    return redeSocial

# e)  `remPost`, que remove um post da rede, correspondente ao `id` recebido.

def remPost(redeSocial, id):
    for post in redeSocial:
        if id== post["id"]:
            redeSocial.remove(post)
            return redeSocial
    return redeSocial

# f) `postsPorAutor`, que devolve uma distribuição de posts por autor (à semelhança do que foi feito nas aulas).

def postsPorAutor(redeSocial):
    res= {}
    for post in redeSocial:
        autor= post["autor"]
        res[autor]= res.get(autor, 0) + 1
    return res

# g) `comentadoPor`, que recebe um autor e devolve a lista de posts comentados por esse autor.

def comentadoPor(redeSocial, autor):
    comentadopor=[]
    for post in redeSocial:
        for comentario in post["comentarios"]:
            if autor== comentario["autor"]:
                comentadopor.append(post)
    return comentadopor