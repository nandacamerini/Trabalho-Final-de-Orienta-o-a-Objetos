from model.Usuario import Usuario

class Bibliotecario(Usuario):
    def __init__(self, codigo: int, nome: str, login: str, senha: str):
        super().__init__(codigo, nome, login, senha)

    def getEmprestimosVisiveis(self, biblioteca) -> list:
        return list(biblioteca.getEmprestimos())

    def menu(self, biblioteca, dataAtual):
        # Igual ao menu do cliente, mas sem a opção de renovar
        escolhaUsuario = 0

        while escolhaUsuario != 4:
            print(
                "1 - Visualizar Empréstimos\n"
                "2 - Visualizar Livros\n"
                "3 - Sobre\n"
                "4 - Sair\n"
            )

            try:
                escolhaUsuario = int(input("Escolha uma opção: "))
            except ValueError:
                print("Número inválido\n")
                continue

            print()

            if escolhaUsuario == 1:
                self.mostrarEmprestimosVisiveis(biblioteca, dataAtual)

            elif escolhaUsuario == 2:
                biblioteca.mostrarLivros()

            elif escolhaUsuario == 3:
                self.visualizarSobre()

            elif escolhaUsuario == 4:
                print(f"Até a próxima {self.getNome()}")

            else:
                print("Número inválido\n")
