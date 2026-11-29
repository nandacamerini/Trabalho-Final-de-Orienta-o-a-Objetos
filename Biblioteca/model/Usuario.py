from abc import ABC, abstractmethod
from model.Empresa import Empresa

class Usuario(ABC):
    def __init__(self, codigo: int, nome: str, login: str, senha: str):
        self.__codigo = codigo
        self.__nome = nome
        self.__login = login
        self.__senha = senha

    #    @abstractmethod
    #    def tipo(self):
    #        pass

    @abstractmethod
    def menu(self, biblioteca, dataAtual):
        pass

    @abstractmethod
    def getEmprestimosVisiveis(self, biblioteca) -> list:
        pass

    def mostrarEmprestimosVisiveis(self, biblioteca, dataAtual):
        # Cada tipo de usuário decide quais empréstimos vê
        # (getEmprestimosVisiveis), mas a exibição é igual para todos
        emprestimos = self.getEmprestimosVisiveis(biblioteca)

        if not emprestimos:
            print("Nenhum empréstimo encontrado.\n")
            return

        for emp in emprestimos:
            print(emp)

            multa = emp.calcularMulta(dataAtual)

            if multa > 0:
                valorMulta = f"{multa:.2f}".replace(".", ",")
                print(f"Multa por atraso: R$ {valorMulta}")

            print("-" * 40)

        print()

    def visualizarSobre(self):
        # Mostra os dados da empresa e do grupo
        Empresa().mostrarSobre()

    def __str__(self) -> str:
        return f"Código: {self.__codigo} | Nome: {self.__nome} | Login: {self.__login}"

    def getCodigo(self):
        return self.__codigo

    def setCodigo(self, codigo):
        self.__codigo = codigo

    def getNome(self):
        return self.__nome

    def setNome(self, nome):
        self.__nome = nome

    def getLogin(self):
        return self.__login

    def setLogin(self, login):
        self.__login = login

    def getSenha(self):
        return self.__senha

    def setSenha(self, senha):
        self.__senha = senha

    def autenticar(self, login, senha):
        return self.__login == login and self.__senha == senha