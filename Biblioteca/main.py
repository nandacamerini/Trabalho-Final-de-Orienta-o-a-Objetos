from model.Biblioteca import Biblioteca
from model.Empresa import Empresa
from datetime import datetime
import hashlib


def fazerLogin(biblioteca):
    # Pede login e senha e devolve o usuário encontrado (ou None)
    login = input("Informe o login do usuário: ").strip()
    senha = input("Informe a senha do usuário: ").strip()

    # As senhas do usuarios.txt estão em SHA-256,
    # então a senha digitada também precisa ser convertida
    senhaHash = hashlib.sha256(senha.encode()).hexdigest()

    for usuario in biblioteca.getUsuarios():
        if usuario.autenticar(login, senhaHash):
            return usuario

    return None


def principal():
    dataAtual = datetime.now()

    try:
        # Carrega usuários, livros e empréstimos dos arquivos .txt
        biblioteca = Biblioteca()
        biblioteca.carregarArquivos()

        Empresa().mostrarBanner()

        usuario = fazerLogin(biblioteca)

        if usuario is None:
            print("Acesso negado: login ou senha inválidos.")
        else:
            print(f"\nBem-vindo(a), {usuario.getNome()}!\n")
            # Polimorfismo: cada tipo de usuário mostra o seu próprio menu
            usuario.menu(biblioteca, dataAtual)

    finally:
        print("Sistema encerrado.")


if __name__ == "__main__":
    principal()
