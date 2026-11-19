# Criando um Carrinho de Compras com Agregação:
    # Implemente a seguinte estrutura com agregação, incluindo sobrecarga do operador + para adicionar produtos ao carrinho de compras.
    # Carrinho
    # + produtos(0..n)
    # @total
    # Produto
    # + nome
    # + preço
translation = str.maketrans({",": ".", ".": ","})

# Passo 1: Criar classe Carrinho
class Carrinho:
    def __init__(self, produtos: list[str | int | float] | None = None) -> None:
        self.produtos = list(produtos) if produtos is not None else []

    @property
    def total(self) -> int | float:
        total: int | float = 0
        for i in self.produtos[1::2]:
            total += i
        return total

    def __str__(self) -> str:
        produto: list[str] = []
        for i in self.produtos[::2]:
            produto.append(i)
        valor: list[str] = []
        for i in self.produtos[1::2]:
            valor.append(f"(R${i:,.2f})".translate(translation))
        conteudo: str = ""
        for i in range(len(produto)):
            conteudo += f"{produto[i]} {valor[i]}\n"
        return f"{'-' * 30}\n{conteudo}{'-'*30}\nTotal: R$ {self.total:,.2f}".translate(translation)

    def __add__(self, produto: object):
        if not isinstance(produto, Produto) and not isinstance(produto, Carrinho):
            raise TypeError
        if isinstance(produto, Produto):
            self.produtos.append(produto.nome)
            self.produtos.append(produto.preco)
        if isinstance(produto, Carrinho):
            self.produtos.extend(produto.produtos)
        return self

# Passo 2: Criar classe Produto
class Produto:
    def __init__(self, nome: str, preco: int | float) -> None:
        self.nome = nome
        self.preco = preco

    def __str__(self) -> str:
        return f"{self.nome} (R${self.preco:,.2f})".translate(translation)

# Passo 3: Exibir o resultado
p1: Produto = Produto("Mouse", 325)
p2: Produto = Produto("Teclado", 433)
p3: Produto = Produto("Memória 256", 1800)
p4: Produto = Produto("Placa de vídeo", 25_999)

c1: Carrinho = Carrinho()
c2: Carrinho = Carrinho()

c1 = c1 + p1 + p3 + p4
c2 = c2 + c1 + p2

print(p1)
print(c1)
print(c2)
# -| AULA 15 - 7 DESAFIOS DE POLIMORFISMO EM PTYHON | DESAFIO 38
