from model.usuario import Usuario
from model.livros import livro
from model.emprestimo import Emprestimo
from datetime import date 

def menu_admin(usuario, sistema, gerenciador):
    while True:
        print(f"\n=== MENU DO ADMIN ({usuario.nome}) ===")
        print("1- Cadastrar usuario")
        print("2- Cadastrar livro")
        print("3- Registrar emprestimo")
        print("4- Registar devolução")
        print("5- Sair")

        opc = input("Escolha: ")

        if opc == "1":
            login = input("Login: ")
            senha = input("Senha: ")
            nome = input("Nome: ")
            novo = Usuario(login, senha, nome)
            gerenciador.adicionar_usuario(novo)
            sistema.usuarios.append(novo)
            print("usuario cadastro com sucesso")
        
        elif opc == "2":
            titulo = input("Titulo: ")
            autor = input("Autor: ")
            genero = input("Genero: ")
            novo_livro = livro(genero, autor, titulo)
            sistema.livros.append(novo_livro)
            print("Livro Cadastrado")

        elif opc == "3":
            print("\n=== REGISTRAR EMPRESTIMO")
            for i, liv in enumerate(sistema.livros):
                print(f"{i+1} - {liv.titulo}")
            idx = int(input("Escolha o livro: ")) - 1

            login = input("login do usuario: ")
            senha = input("senha: ")

            user = gerenciador.validar_login(login, senha)
            if not user:
                print("Usuario nao encontrado")
                continue


            emp = Emprestimo(sistema.livros[idx], user, date.today())
            sistema.emprestimos.append(emp)

            print("Emprestimo Registrado!")

        elif opc == "4":
            print("\n=== DEVOLUÇÃO ===")
            for i, emp in enumerate(sistema.emprestimos):
                print(f"{i+1} - {emp.livro.titulo} ({emp.usuario.nome})")

            idx = int(input("Escolha o emprestimo: ")) - 1

            sistema.emprestimos.pop(idx)
            print("Livro Devolvido!")

        elif opc == "5":
            print("Saindo... \n")
            break

        else:
            print("opçao invalida")
