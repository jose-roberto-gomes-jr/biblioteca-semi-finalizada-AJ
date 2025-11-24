from model.sistema import sistema
from model.gerenciadorUsuarios import GerenciadorUsuarios
from model.usuario import Usuario

from menus.menu_admin import menu_admin
from menus.menu_cliente import menu_cliente
from model.gerenciadorArquivos import GerenciadorArquivos

GerenciadorArquivos.salvar_usuarios(sistema.usuarios)


if __name__ == '__main__':
    ger = GerenciadorUsuarios()
    admin = Usuario("admin", "admin", "Adminstrador")
    u1 = Usuario('bruno', "1234", "Bruno")
    u2 = Usuario('joao', "abcd", "João")

    ger.adicionar_usuario(admin)
    ger.adicionar_usuario(u1)
    ger.adicionar_usuario(u2)

    sistema.usuarios.extend([admin, u1, u2])

    print("\n=== SISTEMA DE BIBLIOTECA ===")

    login_digitado = input("Login: ")
    senha_digitada = input("Senha: ")

    usuario = ger.validar_login(login_digitado, senha_digitada)

    if usuario.login == "admin":
        menu_admin(usuario, sistema, ger)
      
    else:
        menu_cliente(usuario, sistema)

