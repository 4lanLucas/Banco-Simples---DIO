import funcoes

executar = True
saldo = 0
limite_saque = 500
contador_saques = 0

usuarios = []
contas = []
extrato = ""

# def depositar(valor, saldo):
#     # verifica se o valor de saque é positivo
#     if valor > 0:
#         saldo += valor
#         print(f"\nDepósito de R$ {valor:.2f} realizado com sucesso!")
#     else:
#         print("\nOperação falhou! O valor informado é inválido.")
#     return saldo

# def sacar(valor, saldo, limite_saque, contador_saques):
#     # verifica se o valor de saque é positivo
#     if valor > 0:
#         # verifica se o valor é menor que o limite de saque
#         if(valor > limite_saque):
#             print("\nOperação falhou! O valor do saque excede o limite.")
#             return saldo, contador_saques
        
#         # verifica se o usuário possui saldo suficiente para saque
#         if(valor > saldo):
#             print("\nOperação falhou! Saldo insuficiente para saque.")
#             return saldo, contador_saques
        
#         # verifica se o usuario ainda possui saques disponveis
#         if(contador_saques >= 3):
#             print("\nOperação falhou! Número máximo de saques diários excedido.")
#             return saldo, contador_saques
        
#         saldo -= valor
#         contador_saques += 1
        
#         print(f"\nSaque de R$ {valor:.2f} realizado com sucesso!")
#         return saldo, contador_saques
    
#     else:
#         print("\nOperação falhou! O valor informado é inválido.")
#         return saldo, contador_saques
        
while executar:
    print("\nBem vindo ao sistema bancário!")
    print("Escolha uma opção:")
    print("1 - depósito")
    print("2 - saque")
    print("3 - extrato")
    print("4 - criar usuário")
    print("5 - criar conta corrente")
    print("6 - sair")

    opcao = int(input("Digite a opção desejada: "))

    match opcao:
        case 1: # deposito
            try:
                valor = int(input("Digite o valor do depósito: "))
                saldo, extrato = funcoes.deposito(saldo, valor, extrato)
            except ValueError:
                print("\nValor inválido! Tente novamente.")
                
        case 2: # deposito
            try:
                valor = int(input("Digite o valor do saque: "))
                saldo, extrato = funcoes.saque(
                    saldo= saldo,
                    valor= valor,
                    extrato= extrato,
                    limite= limite_saque,
                    numero_saques= contador_saques,
                    limite_saques= 3
                )
            except ValueError:
                print("\nValor inválido! Tente novamente.")
                
        case 3: # extrato
            funcoes.imprimir_extrato(saldo, extrato= extrato)
            
        case 4: # criar usuario
            nome_usuario = input("Digite o nome do usuário: ")
            cpf_usuario = input("Digite o CPF do usuário: ")
            data_nascimento_usuario = input("Digite a data de nascimento do usuário (dd-mm-aaaa): ")
            endereco_usuario = input("Digite o endereço do usuário (logradouro, nro - bairro - cidade/sigla estado): ")


            novo_usuario = funcoes.criar_usuario(
                nome= nome_usuario,
                cpf= cpf_usuario,
                data_nascimento= data_nascimento_usuario,
                endereco= endereco_usuario,
                usuarios= usuarios
            )
            
            if(novo_usuario):
                usuarios.append(novo_usuario)
                
        case 5: # criar conta
            cpf_usuario = input("Digite o CPF do usuário: ")
            nova_conta = funcoes.criar_conta_corrente(
                cpf_usuario= cpf_usuario,
                usuarios= usuarios,
                contas= contas
            )
            
            if(nova_conta):
                contas.append(nova_conta)
            
        case 6: # sair
            print("Até a próxima...\n")
            executar = False
        case _:
            print("Opção inválida!\n")
            
    
