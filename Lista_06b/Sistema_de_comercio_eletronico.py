import json

class Cliente:
    def __init__(self, id, nome, email, fone):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
    def __str__(self):
        return f"ID: {self.id}, Nome: {self.nome}, Email: {self.email}, Fone: {self.fone}"

class ClienteDAO:
    def __init__(self):
        self.objetos == []
    def inserir(self, cliente):
        self.abrir()
        self.objetos.append(cliente)
        self.salvar()
    def listar(self):
        self.abrir()
        return self.objetos
    def listar_id(self, id):
        self.abrir()
        for cliente in self.objetos:
            if cliente.id == id:
                return cliente
        return None
    def atualizar(self, cliente):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == cliente.id:
                self.objetos[i] = cliente
                self.salvar()
                return True
        return False
    def excluir(self, id):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == id:
                del self.objetos[i]
                self.salvar()
                return True
        return False
    def abrir(self):
        try:
            with open("clientes.json", mode="r") as arquivo:
                self.objetos = json.load(arquivo)
        except FileNotFoundError:
            self.objetos = []
    def salvar(self):
        with open("clientes.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default= vars)

class Venda:
    def __init__ (self, id, data, carrinho, total, idcCiente):
        self.id = id
        self.data = data
        self.carrinho = carrinho
        self.total = total
        self.idcCiente = idcCiente
    def __str__(self):
        return f"ID: {self.id}, Data: {self.data}, Carrinho: {self.carrinho}, Total: {self.total}, ID Cliente: {self.idcCiente}"

class VendaDAO:
    def __init__(self):
        self.objetos == []
    def inserir(self, venda):
        self.abrir()
        self.objetos.append(venda)
        self.salvar()
    def listar(self):
        self.abrir()
        return self.objetos
    def listar_id(self, id):
        self.abrir()
        for venda in self.objetos:
            if venda.id == id:
                return venda
        return None
    def atualizar(self, venda):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == venda.id:
                self.objetos[i] = venda
                self.salvar()
                return True
        return False
    def excluir(self, id):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == id:
                del self.objetos[i]
                self.salvar()
                return True
        return False
    def abrir(self):
        try:
            with open("vendas.json", mode="r") as arquivo:
                self.objetos = json.load(arquivo)
        except FileNotFoundError:
            self.objetos = []
    def salvar(self):
        with open("vendas.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default= vars)

class VendaItem:
    def __init__(self, id, qtd, preco, idVenda, idProduto):
        self.id = id
        self.qtd = qtd
        self.preco = preco
        self.idVenda = idVenda
        self.idProduto = idProduto
    def __str__(self):
        return f"ID: {self.id}, Quantidade: {self.qtd}, Preço: {self.preco}, ID Venda: {self.idVenda}, ID Produto: {self.idProduto}"
    
class VendaItemDAO:
    def __init__(self):
        self.objetos == []
    def inserir(self, vendaItem):
        self.abrir()
        self.objetos.append(vendaItem)
        self.salvar()
    def listar(self):
        self.abrir()
        return self.objetos
    def listar_id(self, id):
        self.abrir()
        for vendaItem in self.objetos:
            if vendaItem.id == id:
                return vendaItem
        return None
    def atualizar(self, vendaItem):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == vendaItem.id:
                self.objetos[i] = vendaItem
                self.salvar()
                return True
        return False
    def excluir(self, id):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == id:
                del self.objetos[i]
                self.salvar()
                return True
        return False
    def abrir(self):
        try:
            with open("vendaItens.json", mode="r") as arquivo:
                self.objetos = json.load(arquivo)
        except FileNotFoundError:
            self.objetos = []
    def salvar(self):
        with open("vendaItens.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default= vars)

class Produto:
    def __init__ (self, id, descricao, preco,estoque, idCategoria):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.estoque = estoque
        self.idCategoria = idCategoria
    def __str__(self):
        return f"ID: {self.id}, Descrição: {self.descricao}, Preço: {self.preco}, Estoque: {self.estoque}, ID Categoria: {self.idCategoria}"
    
class ProdutoDAO:
    def __init__(self):
        self.objetos == []
    def inserir(self, produto):
        self.abrir()
        self.objetos.append(produto)
        self.salvar()
    def listar(self):
        self.abrir()
        return self.objetos
    def listar_id(self, id):
        self.abrir()
        for produto in self.objetos:
            if produto.id == id:
                return produto
        return None
    def atualizar(self, produto):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == produto.id:
                self.objetos[i] = produto
                self.salvar()
                return True
        return False
    def excluir(self, id):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == id:
                del self.objetos[i]
                self.salvar()
                return True
        return False
    def abrir(self):
        try:
            with open("produtos.json", mode="r") as arquivo:
                self.objetos = json.load(arquivo)
        except FileNotFoundError:
            self.objetos = []
    def salvar(self):
        with open("produtos.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default= vars)

class Categoria:
    def __init__(self,id,descricao):
        self.id = id
        self.descricao = descricao
    def __str__(self):
        return f"ID: {self.id}, Descrição: {self.descricao}"

class CategoriaDAO:
    def __init__(self):
        self.objetos == []
    def inserir(self, categoria):
        self.abrir()
        self.objetos.append(categoria)
        self.salvar()
    def listar(self):
        self.abrir()
        return self.objetos
    def listar_id(self, id):
        self.abrir()
        for categoria in self.objetos:
            if categoria.id == id:
                return categoria
        return None
    def atualizar(self, categoria):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == categoria.id:
                self.objetos[i] = categoria
                self.salvar()
                return True
        return False
    def excluir(self, id):
        self.abrir()
        for i in range(len(self.objetos)):
            if self.objetos[i].id == id:
                del self.objetos[i]
                self.salvar()
                return True
        return False
    def abrir(self):
        try:
            with open("categorias.json", mode="r") as arquivo:
                self.objetos = json.load(arquivo)
        except FileNotFoundError:
            self.objetos = []
    def salvar(self):
        with open("categorias.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default= vars)


class UI:
    @staticmethod
    def main():
        while True:
            opcao = UI.menu_principal()
            if opcao == 1:
                UI.menu_cliente()
            elif opcao == 2:
                UI.menu_produto()
            elif opcao == 3:
                UI.menu_categoria()
            elif opcao == 0:
                print("Saindo...")
                break
          
    @staticmethod
    def menu_principal():
        print("=== MENU PRINCIPAL ===")
        print("1 - Cliente")
        print("2 - Produto")
        print("3 - Categoria")
        print("0 - Sair")
        return int(input("Escolha: "))
        
    
    @staticmethod
    def inserir():
        print("Cadastro de Cliente")
        id = int(input("Digite o ID do cliente: "))
        nome = input("Digite o nome do cliente: ")
        email = input("Digite o email do cliente: ")
        fone = input("Digite o telefone do cliente: ")
        cliente = Cliente(id, nome, email, fone)
        clienteDAO = ClienteDAO()
        clienteDAO.inserir(cliente)

    @staticmethod
    def listar():
        print("Listagem de Clientes")
        clienteDAO = ClienteDAO()
        for cliente in clienteDAO.listar(): print(cliente)
    @staticmethod
    def listar_id():
        print("Listagem de Cliente por ID")
        id = int(input("Digite o ID do cliente: "))
        clienteDAO = ClienteDAO()
        cliente = clienteDAO.listar_id(id)
        if cliente: print(cliente)
        else: print("Cliente não encontrado.")
    @staticmethod
    def atualizar():
        print("Atualização de Cliente")
        id = int(input("Digite o ID do cliente: "))
        nome = input("Digite o nome do cliente: ")
        email = input("Digite o email do cliente: ")
        fone = input("Digite o telefone do cliente: ")
        cliente = Cliente(id, nome, email, fone)
        clienteDAO = ClienteDAO()
        if clienteDAO.atualizar(cliente):
            print("Cliente atualizado com sucesso.")
        else:
            print("Cliente não encontrado.")
    @staticmethod
    def excluir():
        print("Exclusão de Cliente")
        id = int(input("Digite o ID do cliente: "))
        clienteDAO = ClienteDAO()
        if clienteDAO.excluir(id):
            print("Cliente excluído com sucesso.")
        else:
            print("Cliente não encontrado.")
    @staticmethod
    def abrir():
        print("Abrindo arquivo de clientes...")
        clienteDAO = ClienteDAO()
        clienteDAO.abrir()
    @staticmethod
    def salvar():
        print("Salvando arquivo de clientes...")
        clienteDAO = ClienteDAO()
        clienteDAO.salvar()