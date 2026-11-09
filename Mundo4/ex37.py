# Criando Mensagens, Alertas e Erros com Polimorfismo:
    # Implemente um sistema de mensagens padronizadas usando orientação a objetos.
    # Mensagem
    # # mensagem
    # # tipo
    # # icone
    # + mostrar()
    # Erro
    # Alerta
from rich import print
from rich.panel import Panel


# Passo 1: Criar classe Mensagem
class Mensagem:
    def __init__(self, mensagem: str) -> None:
        self._mensagem = mensagem
        self._tipo = "AVISO"
        self._icone = ":left_speech_bubble:"
        self._style = "none"
        self._border_style = "none"

    @property
    def mensagem(self) -> str:
        return self._mensagem

    @mensagem.setter
    def mensagem(self, mensagem: str) -> None:
        self._mensagem = mensagem

    @property
    def tipo(self) -> str:
        return self._tipo

    @property
    def icone(self) -> str:
        return self._icone

# Passo 2: Criar método mostrar()
    def mostrar(self) -> None:
        print(Panel(
              self.mensagem,
              title = f"{self.icone}  {self.tipo} {self.icone}",
              style = self._style,
              border_style = self._border_style,
              width = 60
        ))

# Passo 3: Criar classe Erro
class Erro(Mensagem):
    def __init__(self, mensagem: str) -> None:
        super().__init__(mensagem)
        self._tipo = "ERRO"
        self._icone = ":no_entry_sign:"
        self._style = "yellow on red"
        self._border_style = "yellow on red"

# Passo 4: Criar classe Alerta
class Alerta(Mensagem):
    def __init__(self, mensagem: str) -> None:
        super().__init__(mensagem)
        self._tipo = "ALERTA"
        self._icone = ":warning:"
        self._style = "black on yellow"
        self._border_style = "black on yellow"

# Passo 5: Exibir o resultado
Mensagem("Olá, Gafanhoto!").mostrar()
Alerta("Olá, Gafanhoto").mostrar()
Erro("Olá, Gafanhoto").mostrar()
# -| AULA 15 - 7 DESAFIOS DE POLIMORFISMO EM PTYHON | DESAFIO 37
