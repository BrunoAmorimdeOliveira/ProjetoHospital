import user as u
medico = {}
    # DEFININDO UM DICIONÁRIO COMO ESTRUTURA DE DADOS PARA A CLASSE

class medico(u.User):
    def __init__(self): # Construindo a classe e definindo argumentos posicionais obrigatórios
        super().__init__()
        self.__crm = None # Defenindo atributo crm
        self.data = None # Defenind atributo data de contrtação
    
    #GETTER
    @property
    def crm(self):
        return self.__crm
    
    #SETTER
    @crm.setter
    def crm(self, novo_crm):
        self.__crm =  novo_crm


    # Criando um método para cadastar o médico
    def CadastrarMedico(self):
       self.medico[self.__nome] = {"crm":self.crm,"Data_Contratação":self.dataContratacao}
    # Esse método busca exibir através de um dicionario formado pelo 
    # nome do médico contendo chaves e valores correspondentes a 
    # os atributos da classe, sendo eles o crm e data de contratação

    # Este metodo busca listar o médico que assim foram cadastrados 
    # através do método CadatratrarMedico
    # Nele usamos a estrutura try except
    # com o try buscamos o nome colocado
    # pelo usuário ao instânciar o método
    # caso o nome não seja encontrado caimos no except, 
    # que esta definido um KeyError(erro de chave), e que
    # exibirá uma mensagem de erro setada
    # No return Caso o nome seja encotrado ele será exibido
    # finnaly com mensagem setada para usuário informando o fim da execução 
    def ListarMedico(self, nome):
        try:
            nomeEncontrado = self.medico[nome]
        except (KeyError):
            print("Nome não existente")
        else:
            return nomeEncontrado
        finally:
            print("Operação Concluída")    