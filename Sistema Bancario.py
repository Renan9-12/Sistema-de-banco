class Cliente:
    def __init__(self,cpf,nome,sobrenome):
        self.cpf = cpf
        self.nome = nome
        self.sobrenome = sobrenome

    def __str__(self):
        return f"CPF: {self.cpf}, Nome: {self.nome}, SobreNome: {self.sobrenome}"

class Conta:
    def __init__(self,agencia,numero,saldo,cliente):
        self.agencia = agencia
        self.numero = numero
        self.saldo = saldo
        self.titular = cliente

    def credito(self, valor):
        self.saldo += valor

    def debito(self, valor):
        self.saldo -= valor

    def __str__(self):
        return f"Agência: {self.agencia}, Número: {self.numero}, Saldo: {self.saldo}, Cliente: {self.titular}"

clientes = []
contas = []

def menu():
    print("====SISTEMA BANCÁRIO==v.1.0")
    print("1 - Cadastrar Cliente======")
    print("2 - Cadastrar Conta========")
    print("3 - Imprimir Clientes======")
    print("4 - Imprimir Contas========")
    print("5 - Depositar um Valor=====")
    print("6 - Sair===================")
    print("===========================")

def cadastrarCliente():
    cpf = int(input("Informe o CPF:"))
    nome = input("Informe o nome:")
    sobrenome = input("Informe o sobrenome:")

    if clientes:
        #percorre a lista dos clientes verificando se o cpf já existe
        cpfexiste = False
        for c in clientes:
            if c.cpf == cpf:
                print("O CPF já está cadastrado")
                cpfexiste = True
                break

        if not cpfexiste:
            cliente1 = Cliente(cpf,nome,sobrenome)
            clientes.append(cliente1)
            print("Cadastrado com sucesso!")
    else:
        cliente1 = Cliente(cpf, nome, sobrenome)
        clientes.append(cliente1)
        print("Cadastrado com sucesso!")

def cadastrarConta():
    if not clientes:
        print("Não existem clientes cadastrados!")
        return

    agencia = input("Informe a agência: ")
    numero = input("Informe o número: ")
    saldo = float(input("Informe o saldo: "))

    for c in contas:
        if c.numero == numero:
            print("Número já existente!")
            return

    #listando os clientes existentes
    for p,c in enumerate(clientes,1):
        print(f"{p} - {c}")

    #o usuário escolhe um cliente informando a posição
    op = int(input("Escolha um cliente:"))
    #criando o objeto Conta
    if 0 < op <= len(clientes):
        conta = Conta(agencia,numero,saldo,clientes[op-1])
        # adicionando na lista de contas
        contas.append(conta)
        print("Conta Cadastrada com sucesso!")
    else:
        print("Posição inexistente!")

def imprimirClientes():
    if clientes:
        print("====Lista de Clientes====")
        for c in clientes:
            print(c)
    else:
        print("Não existem clientes cadastrados!")

def imprimirContas():
    if contas:
        print("====Lista de Contas====")
        for c in contas:
            print(c)
    else:
        print("Não existem contas cadastrados!")


def depositar():
    if not contas:
        print("Não existem contas cadastradas!")
        return

    print("Contas cadastradas")
    imprimirContas()

    numero = input("Informe o número da conta que deseja fazer o depósito: ")
    achou = False
    for c in contas:
        if c.numero == numero:
            print(c)
            valor = float(input("Informe um valor para depositar: "))
            c.credito(valor)
            print("Depósito realizado com sucesso!")
            achou = True
            break

    if not achou:
        print("Conta não encontrada!")




while True:
    menu()
    opcao = int(input("Informe uma opção: "))
    if opcao == 1:
        cadastrarCliente()
    elif opcao == 2:
        cadastrarConta()
    elif opcao == 3:
        imprimirClientes()
    elif opcao == 4:
        imprimirContas()
    elif opcao == 5:
        depositar()
    elif opcao == 6:
        break
    else:
        print("<<Opção Inválida>>")