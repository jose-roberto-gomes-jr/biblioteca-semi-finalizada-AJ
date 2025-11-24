from model.usuario import Usuario
class GerenciadorUsuarios:
    def __init__(self):
        self.usuarios = []

    def adicionar_usuario(self, usuario):
        self.usuarios.append(usuario)

    def validar_login(self, login, senha):
        for usuario in self.usuarios:
            if usuario.login == login and usuario.senha == senha:
                return usuario
        return None