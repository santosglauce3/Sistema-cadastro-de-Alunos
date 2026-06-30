alunos=[]
def cadastrar():
    nome=input("digite o nome do aluno:")
    print("Aluno cadastrado")
    alunos.append(nome)
     

def listar():
    for aluno in alunos:
     print(aluno)
    


while True:
     
    print("1- cadastrar")
    print("2-Listar")
    print( "3-sair ")
    opcao=(input("Digite uma opção"))

    if opcao=="1":
     cadastrar()

    elif opcao=="2":
       listar()

    elif opcao=="3":
        print("programa encerrado")
        break
