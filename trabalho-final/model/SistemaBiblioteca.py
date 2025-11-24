from model.livros import livro
from model.gerenciadorArquivos import gerenciadorArquivos

class SistemaBiblioteca:
    def __init__(self):
        self.usuarios = []
        self.livros = []        # <-- TODOS OS LIVROS FICAM AQUI
        self.emprestimos = []

        # Criar os 10 livros iniciais como objetos livro()
        livros_iniciais = [
            ("Romance", "Emily Brontë", "O vento dos morros uivantes"),
            ("Fábula", "George Orwell", "A Revolução dos Bichos"),
            ("Drama", "Clarice Lispector", "A hora da Estrela"),
            ("Drama", "Stephen Chbosky", "As Vantagens de ser Invisível"),
            ("Terror", "Stephen King", "Salem's Lot"),
            ("Drama", "José Mauro de Vasconcelos", "O Meu pé de Laranja Lima"),
            ("Memórias", "Marcelo Rubens Paiva", "Ainda Estou Aqui"),
            ("Terror", "Bram Stoker", "Dracula"),
            ("Infantojuvenil", "Jeff Kinney", "Diário de um Banana"),
            ("Terror", "William Peter Blatty", "O Exorcista")
        ]

        # adicionar todos na lista principal
        for gen, autor, titulo in livros_iniciais:
            #novo = livro(gen, autor, titulo)
            #novo.disponivel = True    # atributo novo
            self.livros.append(livro(gen, autor, titulo))

        gerenciadorArquivos.salvar_livros(self.livros)

        def adicionar_livro(self, livro_novo):
            self.livros.append(livro_novo)
            gerenciadorArquivos.salvar_livros(self.livros)  

    def listar_emprestimos(self):
        if len(self.emprestimos) == 0:
            print('Não há emprestimos registrados.')
            return

        print("\n===== LISTA DE EMPRÉSTIMOS ======")

        for emp in self.emprestimos:
            print(f"Livro: {emp.livro.titulo} | Usuario: {emp.usuario.nome} | Data: {emp.data_emprestimo}")
