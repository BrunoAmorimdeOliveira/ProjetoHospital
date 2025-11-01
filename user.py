class User:
    usuario = {}
    def __init__(self, nome, cpf, dataEntrada):
        self.__nome = None
        self.cpf = None
        self.dataEntrada = None


    #GETTER
    @property
    def nome_usuario(self):
        return self.__nome 

    #SETTER
    @nome_usuario.setter
    def nome_usuario(self, novo_nome):
        self.__nome = novo_nome
    

    def cadastrar_cpf(self):
        cpf = input('Digite seu CPF: ')
        self.cpf = cpf
        return self.cpf
    
    def cadastrar(self):
        usuario = (self.__nome, self.cpf)
