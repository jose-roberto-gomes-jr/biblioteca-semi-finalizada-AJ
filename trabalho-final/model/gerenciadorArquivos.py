class gerenciadorArquivos:

    @staticmethod
    def salvar_usuarios(usuario, caminho=usuarios.txt):
        with open(caminho, "w", encoding="utf-8") as arq:
            for u in usuarios:
                tipo = "admin" if u.login == "admin" else "cliente"
                arq.write(f"{u.login}; {u.senha};{u.nome};{tipo}\n")

    @staticmethod
    def carregar_usuarios(caminho="usuarios.txt"):
        from model.usuario import Usuario
        usuarios = []
        try:
            with open(caminho, "r", encoding="utf-8") as arq:
                for linha in arq:
                    login, senha, nome, tipo = linha.strip().split(";")
                    usuarios.append(Usuario(login, senha, nome))
        except FileNotFoundError:
            pass
        return usuarios
    
    @staticmethod
    def salvar_livros(livros, caminho = livros.txt):
        with open(caminho, "w", encoding="utf-8") as arq:
            for l in livros:
                arq.write(f"{l.genero};{l.autor};{l.titulo};{l.disponivel}")

    @staticmethod
    def carregar_livros(caminho="livros.txt"):
        from model.livros import livro
        livros = []
        try:
            with open(caminho, 'r', encoding="utf-8") as arq:
                for linha in arq:
                    genero, autor, titulo, disponivel = linha.strip().split(";")
                    novo = livro(genero, autor, titulo)
                    novo.disponivel = (disponivel == "True")
                    livros.append(novo)
        except FileNotFoundError:
            pass
        return livros
