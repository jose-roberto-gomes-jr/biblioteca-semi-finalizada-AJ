class livro:
    def __init__(self, genero, autor, titulo):
        self.genero = genero
        self.autor = autor
        self.titulo = titulo
        self.disponivel = True   # <-- ADICIONAR ISTO

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.genero})"
