# Aprenda REGEX em Python Criando um Validador de Dados:
    # Crie classes para validadores de dados, com os exemplos a seguir:
    # Validador(abstract)
    # + validar_dado()
    # Usuario
    # de 5 a 20 caracteres | Letras minúsculas | Números | Simbolo de sublinhado
    # Email
    # Deve conter uma única @ | Usuário pode conter letras, números e alguns símbolos | Os domínios contém pontos | O TLD encerra com ponto e pelo menos 2 letras
    # Senha
    # Pelo menos 8 caracteres | Pelo menos uma maiúscula | Pelo menos um símbolo
from abc import ABC, abstractmethod
import re


# Passo 1: Criar classe Validador(abstract)
class Validador(ABC):
    pass

# Passo 2: Criar método abstrato polimórfico validar_dado()
    @abstractmethod
    def validar_dado(self, valor: str) -> None:
        pass

# Passo 3: Criar classe Usuario
class Usuario(Validador):
    def validar_dado(self, valor: str) -> None:
        x = re.fullmatch(r"[a-z0-9_]{5,20}", valor)
        if x:
            print(f"Valor: {valor} é válido? SIM")
        else:
            print(f"Valor: {valor} é válido? NÃO")

# Passo 4: Criar classe Email
class Email(Validador):
    def validar_dado(self, valor: str) -> None:
        x = re.fullmatch(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", valor)
        if x:
            print(f"Valor: {valor} é válido? SIM")
        else:
            print(f"Valor: {valor} é válido? NÃO")

# Passo 5: Criar classe Senha
class Senha(Validador):
    def validar_dado(self, valor: str) -> None:
        x = re.fullmatch(r"(?=.*[A-Z])(?=.*[^a-zA-Z0-9]).{8,}", valor)
        if x:
            print(f"Valor: {valor} é válido? SIM")
        else:
            print(f"Valor: {valor} é válido? NÃO")

def validar(objeto: Usuario | Email | Senha, valor: str) -> None:
    try:
        objeto.validar_dado(valor)
    except Exception as erro:
        print(f"Não foi possível validar o valor: {erro}")

# Passo 6: Exibir o resultado
validar(Usuario(), "gs_1234")
validar(Usuario(), "Gs_1234")
validar(Email(), "jkdflsakj@gmail.com")
validar(Email(), "jkdfl sakj@gmail.com")
validar(Senha(), "Te#stando123")
validar(Senha(), "testando123")
# -| AULA 15 - 7 DESAFIOS DE POLIMORFISMO EM PTYHON | DESAFIO 39
