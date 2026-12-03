# Criando um Exportador de Dados com Polimorfismo:
    # Implemente um exportador de dados funcional para JSON e XML.
    # Aluno
    # + nome
    # + curso
    # + serie
    # Usuario
    # + nome
    # + email
    # JSON
    # + exportar()
    # XML
    # + exportar()
import xml.etree.ElementTree as ET
import json


# Passo 1: Criar classe Aluno
class Aluno:
    def __init__(self, nome: str, curso: str, serie: str) -> None:
        self.nome = nome
        self.curso = curso
        self.serie = serie

    def dicionario(self) -> dict[str, str]:
        return {"nome": self.nome, "curso": self.curso, "serie": self.serie}

# Passo 2: Criar classe Usuario
class Usuario:
    def __init__(self, nome: str, email: str) -> None:
        self.nome = nome
        self.email = email

    def dicionario(self) -> dict[str, str]:
        return {"nome": self.nome, "email": self.email}

# Passo 3: Criar classe JSON
class JSON:

    def exportar(self, dados: Aluno | Usuario | list[Aluno | Usuario]) -> None:
        if not isinstance(dados, (Aluno, Usuario, list)) or not dados:
            raise TypeError("Tipo de dado(s) incompatível(is)")

        if isinstance(dados, list):
            if all(isinstance(x, Aluno) for x in dados):
                alunos_list: list[dict[str, str]] = []

                for dado in dados:
                    alunos_list.append(dado.dicionario())

                json_texto = json.dumps(alunos_list, indent = 4, ensure_ascii = False)

            elif all(isinstance(x, Usuario) for x in dados):
                usuarios_list: list[dict[str, str]] = []

                for dado in dados:
                    usuarios_list.append(dado.dicionario())

                json_texto = json.dumps(usuarios_list, indent = 4, ensure_ascii = False)

            else:
                raise TypeError("Tipo de dado(s) incompatível(is)")

        else:
            json_texto = json.dumps(dados.dicionario(), indent = 4, ensure_ascii = False)

        print(json_texto)

# Passo 4: Criar classe XML
class XML:

    def exportar(self, dados: Aluno | Usuario | list[Aluno | Usuario]) -> None:
        raiz = ET.Element("dados")

        if not isinstance(dados, (Aluno, Usuario, list)) or not dados:
            raise TypeError("Tipo de dado(s) incompatível(is)")

        if isinstance(dados, list):
            if all(isinstance(x, (Aluno, Usuario)) for x in dados):
                for dado in dados:
                    xml_texto = ET.SubElement(raiz, dado.__class__.__name__.lower())

                    for chave, valor in dado.dicionario().items():
                        ET.SubElement(xml_texto, chave).text = valor

            else:
                raise TypeError("Tipo de dado incompatível")

        else:
            xml_texto = ET.SubElement(raiz, dados.__class__.__name__.lower())

            for chave, valor in dados.dicionario().items():
                ET.SubElement(xml_texto, chave).text = valor

        ET.indent(raiz)

        xml_texto = ET.tostring(raiz, "unicode")

        print(xml_texto)

def exportar_dados(tipo: JSON | XML, conteudo: Aluno | Usuario | list[Aluno | Usuario]) -> None:
    if isinstance(conteudo, list):
        if (not all(isinstance(x, Aluno) for x in conteudo) and not all(isinstance(x, Usuario) for x in conteudo)) or not conteudo:
            raise TypeError("O tipo do conteúdo deve ser da classe Aluno ou Usuario")

    else:
        if not isinstance(conteudo, (Aluno, Usuario)):
            raise TypeError("O tipo do conteúdo deve ser da classe Aluno ou Usuario")

    tipo.exportar(conteudo)

# Passo 5: Exibir o resultado
u: list[Usuario] = [
    Usuario("Pedro", "pedro@gmail.com"),
    Usuario("Maria", "mariazinha@hotmail.com")
]

a: list[Aluno] = [
    Aluno("Cláudia", "ADS", "2 per"),
    Aluno("Ana", "Adm", "4 per"),
    Aluno("Mario", "Seg", "1 per")
]

exportar_dados(XML(), u)
exportar_dados(JSON(), u)
exportar_dados(XML(), a)
exportar_dados(JSON(), a)
# -| AULA 15 - 7 DESAFIOS DE POLIMORFISMO EM PTYHON | DESAFIO 40
