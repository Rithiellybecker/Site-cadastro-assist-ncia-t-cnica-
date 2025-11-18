import datetime
import json
import os   


if not os.path.exists("clientes.json"):
    with open("clientes.json", "w", encoding="utf-8") as arquivo:
        json.dump([], arquivo)
        
if not os.path.exists("aparelhos.json"):
    with open("aparelhos.json", "w", encoding="utf-8") as arquivo:
        json.dump([], arquivo)

if not os.path.exists("servicos.json"):
    with open("servicos.json", "w", encoding="utf-8") as arquivo:
        json.dump([], arquivo)
        
if not os.path.exists("vendas.json") :
    with open("vendas.json", "w", encoding= "utf-8") as arquivo:
        json.dump([], arquivo)
        
          
class clientes():
                  
    def __init__ (self, nome, idade, telefone, data_cadastro=None):
        self.nome = nome
        self.idade = idade 
        self.telefone = telefone
        if data_cadastro is None:
            self.data_cadastro = datetime.datetime.now()    
        else:
            self.data_cadastro = data_cadastro
            
    def atualizar_telefone(self, novo_telefone):
        self.telefone = novo_telefone
        
    def __str__(self):
        return f"Cliente: {self.nome}, Idade: {self.idade}, Telefone: {self.telefone}"
    
class aparelhos():
  def __init__ (self, marca, modelo, codigo, data_entrada=None, ):
      self.marca = marca 
      self.modelo = modelo 
      self.codigo = codigo 
      if data_entrada is None:
          self.data_entrada = datetime.datetime.now()    
      else:
          self.data_entrada = data_entrada
          
          
class servicos():
    def __init__ (self, descricao, valor, cliente, data_servico=None, custo_servico=0):
        self.descricao = descricao 
        self.valor = valor 
        self.cliente = cliente
        self.custo_servico = custo_servico
        if data_servico is None:
            self.data_servico = datetime.datetime.now()    
        else:
            self.data_servico = data_servico
            

class vendas():
    def __init__(self, produto, quantidade, valor_unitario, data_venda=None, custo_montagem=0):
        self.produto = produto 
        self.quantidade = quantidade 
        self.valor_unitario = valor_unitario
        self.custo_montagem = custo_montagem
        if data_venda is None:
            self.data_venda = datetime.datetime.now()    
        else:
            self.data_venda = data_venda
            
            

opcao = -1

while opcao != 0:   
    
    print("1 - Cadastrar Cliente")
    print("2 - Cadastrar Aparelho")
    print("3 - Cadastrar Serviço")
    print("4 - Cadastrar Venda")
    print("5 - Consultar Cliente")
    print("6 - Consultar Aparelho")
    print("7 - consultar Serviço")
    print("8 - Consultar Venda")
    print("9 - relatorio de vendas")
    print("10 - relatorio de serviços")
    print("11 - relatorio de gastos")
    print("0 - Sair")
   
    
    opcao = int(input("Escolha uma opção: "))
    
    if opcao == 1:
        nome = input("Nome do cliente: ")
        idade = int(input("Idade do cliente: "))
        telefone = input("Telefone do cliente: ")
        cliente = clientes(nome, idade, telefone)
        
        
        with open("clientes.json", "r+", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            dados.append(cliente.__dict__)
            arquivo.seek(0)
            json.dump(dados, arquivo, default=str, indent=4)
            
        print("Cliente cadastrado com sucesso!")
        
    elif opcao == 2: 
        marca = input("Qual a marca do aparelho? ")
        modelo = input("Qual o modelo do Aparelho? ")
        codigo = input("Qual o codigo do aparelho? ")
        aparelho = aparelhos(marca, modelo, codigo)
        
        with open("aparelhos.json", "r+", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            dados.append(aparelho.__dict__)
            arquivo.seek(0)
            json.dump(dados, arquivo, default=str, indent=4)
        
        print("Aparelho cadastrado com sucesso!")
        
    elif opcao == 3:
        descricao = input("Descrição do serviço: ")
        valor = float(input("Valor do serviço: "))
        cliente = input("Cliente do serviço: ")
        custo_servico = float(input("Custo da peça usada no serviço: R$ "))

        servico = servicos(descricao, valor, cliente, custo_servico=custo_servico)

        with open("servicos.json", "r+", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            dados.append(servico.__dict__)
            arquivo.seek(0)
            json.dump(dados, arquivo, default=str, indent=4)
        
        print("Serviço cadastrado com sucesso!")
        
    elif opcao == 4:
        produto = input("Produto vendido: ")
        quantidade = int(input("Quantidade vendida: "))
        valor_unitario = float(input("Valor unitário do produto: "))
        custo_montagem = float(input("Custo da montagem: ")) 
        venda = vendas(produto, quantidade, valor_unitario)
        
        with open("vendas.json", "r+", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            dados.append(venda.__dict__)
            arquivo.seek(0)
            json.dump(dados, arquivo, default=str, indent=4)
        
        print("Venda cadastrada com sucesso!")

    elif opcao == 5:
        with open("clientes.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            for cliente in dados:
                print(cliente)
                
    elif opcao == 6:
        with open("aparelhos.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            for aparelho in dados:
                print(aparelho)
                
    elif opcao == 7:
        with open("servicos.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            for servico in dados:
                print(servico)
    
    elif opcao == 8:
        with open("vendas.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            for venda in dados:
                print(venda)
                
    elif opcao == 9:
        with open("vendas.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            total_vendas = sum(venda['quantidade'] * venda['valor_unitario'] for venda in dados)
            print(f"Total de vendas: R$ {total_vendas:.2f}")
            
    elif opcao == 10:
        with open("servicos.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            total_servicos = sum(servico['valor'] - (servico['custo_valor']) for servico in dados)
            print(f"Total de serviços: R$ {total_servicos:.2f}")
        
    elif opcao == 11:
        with open("vendas.json", "r", encoding="utf-8") as arquivo_vendas:
            dados_vendas = json.load(arquivo_vendas)
            total_vendas = sum(venda['quantidade'] * venda['valor_unitario'] for venda in dados_vendas)
        
        with open("servicos.json", "r", encoding="utf-8") as arquivo_servicos:
            dados_servicos = json.load(arquivo_servicos)
            total_servicos = sum(servico['valor'] for servico in dados_servicos)
        
        total_gastos = total_vendas + total_servicos 
        print(f"Total de gastos (vendas + serviços): R$ {total_gastos:.2f}")
        