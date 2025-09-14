
executar = True
saldo = 0
limite_saque = 500
contador_saques = 0

def depositar(valor, saldo):
    # verifica se o valor de saque é positivo
    if valor > 0:
        saldo += valor
        print(f"\nDepósito de R$ {valor:.2f} realizado com sucesso!")
    else:
        print("\nOperação falhou! O valor informado é inválido.")
    return saldo

def sacar(valor, saldo, limite_saque, contador_saques):
    # verifica se o valor de saque é positivo
    if valor > 0:
        # verifica se o valor é menor que o limite de saque
        if(valor > limite_saque):
            print("\nOperação falhou! O valor do saque excede o limite.")
            return saldo, contador_saques
        
        # verifica se o usuário possui saldo suficiente para saque
        if(valor > saldo):
            print("\nOperação falhou! Saldo insuficiente para saque.")
            return saldo, contador_saques
        
        # verifica se o usuario ainda possui saques disponveis
        if(contador_saques >= 3):
            print("\nOperação falhou! Número máximo de saques diários excedido.")
            return saldo, contador_saques
        
        saldo -= valor
        contador_saques += 1
        
        print(f"\nSaque de R$ {valor:.2f} realizado com sucesso!")
        return saldo, contador_saques
    
    else:
        print("\nOperação falhou! O valor informado é inválido.")
        return saldo, contador_saques
        
while executar:
    print("\nBem vindo ao sistema bancário!")
    print("Escolha uma opção:")
    print("1 - depósito")
    print("2 - saque")
    print("3 - extrato")
    print("4 - sair")

    opcao = int(input("Digite a opção desejada: "))

    match opcao:
        case 1:
            try:
                valor = int(input("Digite o valor do depósito: "))
                saldo = depositar(valor, saldo)
            except ValueError:
                print("\nValor inválido! Tente novamente.")
        case 2:
            try:
                valor = int(input("Digite o valor do saque: "))
                saldo, contador_saques = sacar(valor, saldo, limite_saque, contador_saques)
            except ValueError:
                print("\nValor inválido! Tente novamente.")
        case 3:
            print("\n--- Extrato ---\n")
            print(f"Saldo: R$ {saldo:.2f}")
            print(f"Limite de Saque: R$ {limite_saque:.2f}")
            print(f"Total de Saques: {contador_saques}")
            print("----------------\n")
        case 4:
            print("Até a próxima...\n")
            executar = False
        case _:
            print("Opção inválida!\n")
            
    
