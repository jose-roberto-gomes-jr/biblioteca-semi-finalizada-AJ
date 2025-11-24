def menu_cliente(usuario, sistema):
    while True:
        print(f"\n== MENU DO CLIENTE ({usuario.nome}) ===")
        print('1- Visualizar livros')
        print('2- Visualizar meus empréstimos')
        print('3- Sobre')
        print('4- Sair')

        opc = input("Escolha: ")

        if opc == "1":
            print("\n=== LISTA DE LIVROS ===")
            for i, liv in enumerate(sistema.livros):
                status = "Disponível" if liv.disponivel else "Indisponível"
                print(f"{i+1} - {liv.titulo} ({liv.autor}) - {status}")


        elif opc == "2":
            print("\n=== MEUS EMPRÉSTIMOS ===")
            achou = False
            for emp in sistema.emprestimos:
                if emp.usuario == usuario:
                    achou = True
                    print(f'Livro: {emp.livro.titulo} | Data: {emp.data_emprestimo}')
            if not achou:
                print("Você não possui empréstimos.")

        elif opc == "3":
            print("\nSistema de Biblioteca - 2025")
            print("Desenvolvido para a disciplina de Programação Orientada a Objetos.")

        elif opc == "4":
            print("Saindo...")
            break

        else:
            print('Opção inválida')
