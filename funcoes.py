def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    """
    realiza um saque parao o usuario
    """
    
    # verifica se o valor do saque é maior que o saldo
    if valor > saldo:
        print("Saldo insuficiente!")
        return saldo, extrato
    
    # verifica se o valor do saque é maior que o limite
    if numero_saques >= limite_saques:
        print("Limite de saques diários atingido!")
        return saldo, extrato
    
    # verifica se o valor do saque é maior que o limite
    if valor > limite:
        print("Valor do saque excede o limite!")
        return saldo, extrato

    # verifica se o valor do saque é positivo
    if valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque realizado com sucesso!")
    else:
        print("Operação falhou! O valor informado é inválido.")
        return saldo, extrato
    
    
    return saldo, extrato

def deposito(saldo, valor, extrato, /):
    """
    realiza um depósito para o usuário
    """
    
    if valor > 0:
        saldo += valor
        extrato += f"- Depósito: R$ {valor:.2f}\n"
        print("Depósito realizado com sucesso!")
    else:
        print("Operação falhou! O valor informado é inválido.")
        return saldo, extrato
    
    return saldo, extrato

def imprimir_extrato(saldo,/,*, extrato):
    """
    Imprime o extrato do usuario no console
    """
    
    if(not extrato or extrato == ''):
        print("\nNão foram realizadas movimentações.")
        return

    print("\nExtrato:")
    print("Saldo atual: R$ {:.2f}".format(saldo))
    print("Movimentações:")
    print(extrato)
    print("")
    
    return None

def criar_usuario(nome, data_nascimento, cpf, endereco, usuarios):
    """
    cria uma conta de usuario
    """
    
    # verifica se existe um cpf na lista de usuarios
    for usuario in usuarios:
        if(usuario['cpf'] == cpf):
            print('Já existe um usuario com esse CPF!')
            return None
    
    # cria um dict com os dados do usuario
    usuario = {
        'nome': nome,
        'data_nascimento': data_nascimento,
        'cpf': cpf,
        'endereco': endereco
    }

    print('Usuario criado com sucesso!')
    
    return usuario

def criar_conta_corrente(*, cpf_usuario, usuarios, contas):
    """
    Cria uma conta corrente para o usuário
    """
    # pega o último numero de conta da lista de contas
    numero_conta = len(contas) + 1
    usuario_validado = None
    
    # verifica se o cpf do usuario exista na lista de usuarios
    for usuario in usuarios:
        if(usuario['cpf'] == cpf_usuario):
            usuario_validado = usuario
            break
    else:
        print('Usuario não encontrado. Verfique o CPF informado.')
        return None

    # cria um dict com os dados da conta
    conta = {
        'agencia': '0001',
        'numero_conta': numero_conta,
        'usuario': usuario_validado
    }
    
    return conta