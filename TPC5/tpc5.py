# Aplicação para gestão de alunos

#funções
import json

def criarTurma():
    return []

def inserirAluno(turma):
    nome=input("Nome: ")
    id=input("Id: ")
    tpc=float(input("Nota do TPC: "))
    proj=float(input("Nota do projeto: "))
    teste=float(input("Nota do teste: "))
    turma.append((nome, id, [tpc, proj, teste]))

def listarTurma(turma):
    for nome, id, notas in turma:
        print(nome, id, notas)

def consultarAluno(turma):
    alprocurado=input("Id: ")
    for nome, id, notas in turma:
        if id==alprocurado:
            print(nome, id, notas)
            return
    print("não encontrado")

def guardarTurma(turma, ficheiro):
    with open(ficheiro, "w", encoding="utf-8") as f:
        json.dump(turma, f, indent=4, ensure_ascii=False)

def carregarTurma(ficheiro):
    with open(ficheiro, "r", encoding="utf-8") as f:
        dados=json.load(f)
    return [tuple(aluno) for aluno in dados]



#menu
def mostrarMenu():
    print("1: Criar uma turma")
    print("2: Inserir um aluno na turma")
    print("3: Listar a turma")
    print("4: Consultar um aluno por id")
    print("8: Guardar a turma em ficheiro")
    print("9: Carregar uma turma dum ficheiro")
    print("0: Sair da aplicação")

def main():
    turma=[]
    opcao=-1
    while opcao != 0:
        mostrarMenu()
        opcao=int(input("Opção: "))
        if opcao==1:
            turma=criarTurma()
        elif opcao==2:
            inserirAluno(turma)
        elif opcao==3:
            listarTurma(turma)
        elif opcao==4:
            consultarAluno(turma)
        elif opcao==8:
            guardarTurma(turma, "turma.json")
        elif opcao==9:
            turma=carregarTurma("turma.json")
        elif opcao==0:
            print("até breve!")
        else:
            print("opção inválida")

main()