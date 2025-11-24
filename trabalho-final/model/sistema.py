from model.SistemaBiblioteca import SistemaBiblioteca
from model.livros import livro
from model.usuario import Usuario
from model.emprestimo import Emprestimo

sistema = SistemaBiblioteca()

livro1 = livro("Romance", "Antoiny de Saint", "Pequeno Principe")
livro2 = livro("Drama", "James Cameron", "Titanic")

sistema.livros.extend([livro1, livro2])


usuario1 = Usuario("vinicin", "123", "Vinicius")
usuario2 = Usuario("darc", "Rainha321", "Joana Darc")
sistema.usuarios.append(usuario1)
sistema.usuarios.append(usuario2)

from datetime import date

emprestimo1 = Emprestimo(livro1, usuario1, date.today())
emprestimo2 = Emprestimo(livro2, usuario2, date.today())
sistema.emprestimos.append(emprestimo1)
sistema.emprestimos.append(emprestimo2)