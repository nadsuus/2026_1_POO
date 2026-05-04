import json
import datetime

class Cliente:
    def __init__(self, id: int, nome: str, email: str, fone: str):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
        
    def __str__(self):
        return f"{self.id} - {self.nome} - {self.email} - {self.fone}"

    # Métodos Get/Set
    def get_id(self): return self.id
    def set_id(self, id): self.id = id
    def get_nome(self): return self.nome
    def set_nome(self, nome): self.nome = nome
    def get_email(self): return self.email
    def set_email(self, email): self.email = email
    def get_fone(self): return self.fone
    def set_fone(self, fone): self.fone = fone


class Categoria:
    def __init__(self, id: int, descricao: str):
        self.id = id
        self.descricao = descricao

    def __str__(self):
        return f"{self.id} - {self.descricao}"

    # Métodos Get/Set
    def get_id(self): return self.id
    def set_id(self, id): self.id = id
    def get_descricao(self): return self.descricao
    def set_descricao(self, descricao): self.descricao = descricao


class Produto:
    def __init__(self, id: int, descricao: str, preco: float, estoque: int, idCategoria: int = 0):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.estoque = estoque
        self.idCategoria = idCategoria

    def __str__(self):
        return f"{self.id} - {self.descricao} - R$ {self.preco:.2f} - Estoque: {self.estoque} - ID Cat: {self.idCategoria}"

    # Métodos Get/Set
    def get_id(self): return self.id
    def set_id(self, id): self.id = id
    def get_descricao(self): return self.descricao
    def set_descricao(self, descricao): self.descricao = descricao
    def get_preco(self): return self.preco
    def set_preco(self, preco): self.preco = preco
    def get_estoque(self): return self.estoque
    def set_estoque(self, estoque): self.estoque = estoque
    def get_idCategoria(self): return self.idCategoria
    def set_idCategoria(self, idCategoria): self.idCategoria = idCategoria


class Venda:
    def __init__(self, id: int, data: str = "", carrinho: bool = True, total: float = 0.0, idCliente: int = 0):
        self.id = id
        self.data = data if data else datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.carrinho = carrinho
        self.total = total
        self.idCliente = idCliente

    def __str__(self):
        return f"{self.id} - Data: {self.data} - Carrinho: {self.carrinho} - Total: R$ {self.total:.2f} - Cliente ID: {self.idCliente}"

    def get_id(self): return self.id
    def set_id(self, id): self.id = id
    def get_data(self): return self.data
    def set_data(self, data): self.data = data
    def get_carrinho(self): return self.carrinho
    def set_carrinho(self, carrinho): self.carrinho = carrinho
    def get_total(self): return self.total
    def set_total(self, total): self.total = total
    def get_idCliente(self): return self.idCliente
    def set_idCliente(self, idCliente): self.idCliente = idCliente


class VendaItem:
    def __init__(self, id: int, qtd: int, preco: float, idVenda: int = 0, idProduto: int = 0):
        self.id = id
        self.qtd = qtd
        self.preco = preco
        self.idVenda = idVenda
        self.idProduto = idProduto

    def __str__(self):
        return f"{self.id} - Qtd: {self.qtd} - Preço: R$ {self.preco:.2f} - Venda ID: {self.idVenda} - Produto ID: {self.idProduto}"

    def get_id(self): return self.id
    def set_id(self, id): self.id = id
    def get_qtd(self): return self.qtd
    def set_qtd(self, qtd): self.qtd = qtd
    def get_preco(self): return self.preco
    def set_preco(self, preco): self.preco = preco
    def get_idVenda(self): return self.idVenda
    def set_idVenda(self, idVenda): self.idVenda = idVenda
    def get_idProduto(self): return self.idProduto
    def set_idProduto(self, idProduto): self.idProduto = idProduto


# ==========================================
# (DAO)
# ==========================================

class ClienteDAO:
    def __init__(self):
        self.objetos = []

    def inserir(self, obj):
        self.abrir()
        if len(self.objetos) == 0: id = 1
        else: id = (max(self.objetos, key = lambda x : x.id)).id + 1
        obj.id = id
        self.objetos.append(obj)
        self.salvar()

    def listar(self):
        self.abrir()
        self.objetos.sort(key = lambda x : x.nome)
        return self.objetos

    def listar_id(self, id):
        self.abrir()
        for obj in self.objetos:
            if obj.id == id: return obj
        return None        

    def atualizar(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.objetos.append(obj)
            self.salvar()

    def excluir(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.salvar()

    def salvar(self):
        with open("clientes.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default = vars)                  

    def abrir(self):
        self.objetos = []
        try:
            with open("clientes.json", mode="r") as arquivo:
                clientes_json = json.load(arquivo)
                for obj in clientes_json:
                    c = Cliente(obj["id"], obj["nome"], obj["email"], obj["fone"])
                    self.objetos.append(c)        
        except FileNotFoundError:
            self.objetos = []


class CategoriaDAO:
    def __init__(self):
        self.objetos = []

    def inserir(self, obj):
        self.abrir()
        if len(self.objetos) == 0: id = 1
        else: id = (max(self.objetos, key = lambda x : x.id)).id + 1
        obj.id = id
        self.objetos.append(obj)
        self.salvar()

    def listar(self):
        self.abrir()
        self.objetos.sort(key = lambda x : x.descricao)
        return self.objetos

    def listar_id(self, id):
        self.abrir()
        for obj in self.objetos:
            if obj.id == id: return obj
        return None        

    def atualizar(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.objetos.append(obj)
            self.salvar()

    def excluir(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.salvar()

    def salvar(self):
        with open("categorias.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default = vars)                  

    def abrir(self):
        self.objetos = []
        try:
            with open("categorias.json", mode="r") as arquivo:
                dados_json = json.load(arquivo)
                for obj in dados_json:
                    c = Categoria(obj["id"], obj["descricao"])
                    self.objetos.append(c)        
        except FileNotFoundError:
            self.objetos = []


class ProdutoDAO:
    def __init__(self):
        self.objetos = []

    def inserir(self, obj):
        self.abrir()
        if len(self.objetos) == 0: id = 1
        else: id = (max(self.objetos, key = lambda x : x.id)).id + 1
        obj.id = id
        self.objetos.append(obj)
        self.salvar()

    def listar(self):
        self.abrir()
        self.objetos.sort(key = lambda x : x.descricao)
        return self.objetos

    def listar_id(self, id):
        self.abrir()
        for obj in self.objetos:
            if obj.id == id: return obj
        return None        

    def atualizar(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.objetos.append(obj)
            self.salvar()

    def excluir(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.salvar()

    def salvar(self):
        with open("produtos.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default = vars)                  

    def abrir(self):
        self.objetos = []
        try:
            with open("produtos.json", mode="r") as arquivo:
                dados_json = json.load(arquivo)
                for obj in dados_json:
                    p = Produto(obj["id"], obj["descricao"], obj["preco"], obj["estoque"], obj.get("idCategoria", 0))
                    self.objetos.append(p)        
        except FileNotFoundError:
            self.objetos = []


class VendaDAO:
    def __init__(self):
        self.objetos = []

    def inserir(self, obj):
        self.abrir()
        if len(self.objetos) == 0: id = 1
        else: id = (max(self.objetos, key = lambda x : x.id)).id + 1
        obj.id = id
        self.objetos.append(obj)
        self.salvar()

    def listar(self):
        self.abrir()
        return self.objetos

    def listar_id(self, id):
        self.abrir()
        for obj in self.objetos:
            if obj.id == id: return obj
        return None        

    def atualizar(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.objetos.append(obj)
            self.salvar()

    def excluir(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.salvar()

    def salvar(self):
        with open("vendas.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default = vars)                  

    def abrir(self):
        self.objetos = []
        try:
            with open("vendas.json", mode="r") as arquivo:
                dados_json = json.load(arquivo)
                for obj in dados_json:
                    v = Venda(obj["id"], obj["data"], obj["carrinho"], obj["total"], obj["idCliente"])
                    self.objetos.append(v)        
        except FileNotFoundError:
            self.objetos = []


class VendaItemDAO:
    def __init__(self):
        self.objetos = []

    def inserir(self, obj):
        self.abrir()
        if len(self.objetos) == 0: id = 1
        else: id = (max(self.objetos, key = lambda x : x.id)).id + 1
        obj.id = id
        self.objetos.append(obj)
        self.salvar()

    def listar(self):
        self.abrir()
        return self.objetos

    def listar_id(self, id):
        self.abrir()
        for obj in self.objetos:
            if obj.id == id: return obj
        return None        

    def atualizar(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.objetos.append(obj)
            self.salvar()

    def excluir(self, obj):
        x = self.listar_id(obj.id)
        if x != None:
            self.objetos.remove(x)
            self.salvar()

    def salvar(self):
        with open("venda_items.json", mode="w") as arquivo:
            json.dump(self.objetos, arquivo, default = vars)                  

    def abrir(self):
        self.objetos = []
        try:
            with open("venda_items.json", mode="r") as arquivo:
                dados_json = json.load(arquivo)
                for obj in dados_json:
                    vi = VendaItem(obj["id"], obj["qtd"], obj["preco"], obj["idVenda"], obj["idProduto"])
                    self.objetos.append(vi)        
        except FileNotFoundError:
            self.objetos = []


# ==========================================
# UI
# ==========================================

class UI:
    @staticmethod
    def main():
        op = 0
        while op != 99:
            op = UI.menu()
            # Cliente
            if op == 1: UI.cliente_inserir()
            if op == 2: UI.cliente_listar()
            if op == 3: UI.cliente_atualizar()
            if op == 4: UI.cliente_excluir()
            # Categoria
            if op == 5: UI.categoria_inserir()
            if op == 6: UI.categoria_listar()
            if op == 7: UI.categoria_atualizar()
            if op == 8: UI.categoria_excluir()
            # Produto
            if op == 9: UI.produto_inserir()
            if op == 10: UI.produto_listar()
            if op == 11: UI.produto_atualizar()
            if op == 12: UI.produto_excluir()

    @staticmethod
    def menu():
        print("\n" + "="*30)
        print("SISTEMA DE COMÉRCIO ELETRÔNICO")
        print("="*30)
        print("[ CLIENTES ]  1-Inserir  2-Listar  3-Atualizar  4-Excluir")
        print("[CATEGORIAS]  5-Inserir  6-Listar  7-Atualizar  8-Excluir")
        print("[ PRODUTOS ]  9-Inserir 10-Listar 11-Atualizar 12-Excluir")
        print("99-Fim")
        return int(input("Informe uma opção: "))

    # --- CLIENTE ---
    @staticmethod
    def cliente_inserir():                           
        print("\n[ Cadastro de Cliente ]")
        nome = input("Informe o nome: ")
        email = input("Informe o e-mail: ")
        fone = input("Informe o fone: ")
        c = Cliente(0, nome, email, fone)
        ClienteDAO().inserir(c)

    @staticmethod
    def cliente_listar():                            
        print("\n[ Listagem de Clientes ]")
        for c in ClienteDAO().listar(): print(c)

    @staticmethod
    def cliente_atualizar():                         
        UI.cliente_listar()
        id = int(input("Qual o id do cliente a ser atualizado: "))
        nome = input("Informe o novo nome: ")
        email = input("Informe o novo e-mail: ")
        fone = input("Informe o novo fone: ")
        c = Cliente(id, nome, email, fone)
        ClienteDAO().atualizar(c)

    @staticmethod
    def cliente_excluir():                           
        UI.cliente_listar()
        id = int(input("Qual o id do cliente a ser excluído: "))
        c = Cliente(id, "", "", "")
        ClienteDAO().excluir(c)

    # --- CATEGORIA ---
    @staticmethod
    def categoria_inserir():
        print("\n[ Cadastro de Categoria ]")
        descricao = input("Informe a descrição: ")
        cat = Categoria(0, descricao)
        CategoriaDAO().inserir(cat)

    @staticmethod
    def categoria_listar():
        print("\n[ Listagem de Categorias ]")
        for cat in CategoriaDAO().listar(): print(cat)

    @staticmethod
    def categoria_atualizar():
        UI.categoria_listar()
        id = int(input("Qual o id da categoria a ser atualizada: "))
        descricao = input("Informe a nova descrição: ")
        cat = Categoria(id, descricao)
        CategoriaDAO().atualizar(cat)

    @staticmethod
    def categoria_excluir():
        UI.categoria_listar()
        id = int(input("Qual o id da categoria a ser excluída: "))
        cat = Categoria(id, "")
        CategoriaDAO().excluir(cat)

    # --- PRODUTO ---
    @staticmethod
    def produto_inserir():
        print("\n[ Cadastro de Produto ]")
        descricao = input("Informe a descrição do produto: ")
        preco = float(input("Informe o preço: R$ "))
        estoque = int(input("Informe o estoque atual: "))
        
        UI.categoria_listar()
        idCategoria = int(input("Informe o ID da categoria do produto: "))
        
        prod = Produto(0, descricao, preco, estoque, idCategoria)
        ProdutoDAO().inserir(prod)

    @staticmethod
    def produto_listar():
        print("\n[ Listagem de Produtos ]")
        for prod in ProdutoDAO().listar(): print(prod)

    @staticmethod
    def produto_atualizar():
        UI.produto_listar()
        id = int(input("Qual o id do produto a ser atualizado: "))
        descricao = input("Informe a nova descrição: ")
        preco = float(input("Informe o novo preço: R$ "))
        estoque = int(input("Informe o novo estoque: "))
        idCategoria = int(input("Informe o novo ID da Categoria: "))
        
        prod = Produto(id, descricao, preco, estoque, idCategoria)
        ProdutoDAO().atualizar(prod)

    @staticmethod
    def produto_excluir():
        UI.produto_listar()
        id = int(input("Qual o id do produto a ser excluído: "))
        prod = Produto(id, "", 0.0, 0)
        ProdutoDAO().excluir(prod)


# Inicializa o Sistema
if __name__ == "__main__":
    UI.main()