from rich.console import Console
from rich.panel import Panel

# Objeto do rich usado para imprimir com cores no console
console = Console()


class Empresa:
    # Dados da empresa fictícia (troquem pelos dados do grupo)
    NOME_EMPRESA = "Saber Tech"
    NOME_SISTEMA = "BiblioFácil"
    HISTORIA = (
        "A Saber Tech nasceu em 2026, em Juiz de Fora/MG, criada por\n"
        "estudantes da UniAcademia. A ideia surgiu ao conhecer a Biblioteca de\n"
        "Birmingham, que recebe milhões de visitas por ano: bibliotecas assim\n"
        "precisam de sistemas simples e confiáveis. Assim nasceu o BiblioFácil,\n"
        "que deixa o próprio leitor consultar seus empréstimos, renovar livros\n"
        "e ver multas sem precisar de um bibliotecário."
    )

    # Integrantes do grupo: nome e função de cada um
    INTEGRANTES = [
        {"nome": "Heitor", "funcao": "Desenvolvedor"},
        {"nome": "Melissa", "funcao": "Analista de Sistemas"},
        {"nome": "Fernanda", "funcao": "Testador"},
    ]

    def mostrarBanner(self):
        # Mostra o nome do sistema e da empresa dentro de uma moldura
        titulo = f"=== {self.NOME_SISTEMA} | {self.NOME_EMPRESA} ==="
        console.print(Panel(titulo, style="bold cyan"))

    def mostrarSobre(self):
        # Monta o texto da tela Sobre
        texto = f"[bold]Empresa:[/bold] {self.NOME_EMPRESA}\n"
        texto += f"[bold]Sistema:[/bold] {self.NOME_SISTEMA}\n\n"
        texto += f"[bold]História:[/bold]\n{self.HISTORIA}\n\n"
        texto += "[bold]Equipe:[/bold]\n"

        for integrante in self.INTEGRANTES:
            texto += f"- {integrante['nome']}: {integrante['funcao']}\n"

        console.print(Panel(texto, title="Sobre", style="green"))
