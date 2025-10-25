class acompanhante:
    acompanhante = {}

    def __init__(self):
        self.nome = ""
        self.cpfAcompanhante = ""
        self.dtEntrada = ""


    def CadastrarAcompanhante(self):
        self.acompanhante[self.nome] = {"cpf":self.cpfAcompanhante, "dataEntrada":self.dtEntrada}


    def ListarAcompanhante(self, nome):
        try:
            nomeEncontrado = self.acompanhante[nome]
        except (KeyError):
            print("Nome não existente")
        else:
            return nomeEncontrado
        finally:
            print("Operação Concluída")    