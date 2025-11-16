import datetime

class clientes():
    def __init__ (self, nome, idade, telefone, data_cadastro=None):
        self.nome = nome
        self.idade = idade 
        self.telefone = telefone
        if data_cadastro is None:
            self.data_cadastro = datetime.datetime.now()    
        else:
            self.data_cadastro = data_cadastro
            
class aparelhos():
  def __init__ (self, marca, modelo, codigo, data_entrada=None):
      self.marca = marca 
      self.modelo = modelo 
      self.codigo = codigo 
      if data_entrada is None:
          self.data_entrada = datetime.datetime.now()    
      else:
          self.data_entrada = data_entrada
          
          
class servicos():
    def __init__ (self, descricao, valor, cliente, data_servico=None):
        self.descricao = descricao 
        self.valor = valor 
        self.cliente = cliente
        if data_servico is None:
            self.data_servico = datetime.datetime.now()    
        else:
            self.data_servico = data_servico
            

class vendas():
    def __init__(self, produto, quantidade, valor_unitario, data_venda=None):
        self.produto = produto 
        self.quantidade = quantidade 
        self.valor_unitario = valor_unitario
        if data_venda is None:
            self.data_venda = datetime.datetime.now()    
        else:
            self.data_venda = data_venda