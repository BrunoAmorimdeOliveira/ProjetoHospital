class paciente:
    paciente = {} 
    #DEFININDO UM DICIONÁRIO COMO ESTRUTURA DE DADOS
    #PARA A CLASSE

    def __init__(self, nomePaciente, cpfPaciente, dtEntrada):
        self.nome = nomePaciente
        self.cpf = cpfPaciente
        self.dataE = dtEntrada


    def CadastrarAcompanhante(self):
        self.paciente[self.nome] = {"cpf":self.cpf,"dataEntrada":self.dataE}


    def ListarPaciente(self, nome):
        try:
            nomeEncontrado = self.paciente[nome]
        except (KeyError):
            print("Nome não existente")
        else:
            return nomeEncontrado
        finally:
            print("Operação Concluída")    