saldo = 10000.00

# ----------- Funções -----------
def mostrar_menu(): # Função para mostrar as funções do caixa 

    print('''

        =-=-=-=-=- Caixa do Seu Dé -=-=-=-=-=
          
                [ 1 ] Consultar Saldo

                [ 2 ] Sacar
          
                [ 3 ] Depositar
          
                [ 4 ] Sair

''')
    

def consultar_saldo(saldo_atual): # Função para consultar o saldo que inicialmente ja é pré definido

    print(f'Seu saldo atual é de R$ {saldo_atual}.')

mostrar_menu() # Após a resposta do consultar saldo retorna a mostrar o menu
opcao = int(input('Qual opção deseja acessar? ')) # Aparece novamente para selecionar uma opção

def realizar_saque(saldo_atual, valor_saque): # Função responsavel pelo saque
    
    # Confere se o valor do saque é 0, caso seja retorna para o começo
    if saque <= 0:
        print('O valor do saque deve ser maior que 0!')
        return saldo_atual

    # Confere se o saque é maior que o saldo atual, caso seja informa que o saldo e insuficiente e volta pro começo
    if saque > saldo_atual:
        print('Saldo insuficiente!')
        return saldo_atual

    # Confere se o saque é menor que o saldo atual, caso seja faz o desconto do saque no saldo e informa o valor do saque e do saldo após o saque.
    if saque < saldo_atual:
        saldo_atual -= saque
        print(f'O saque de R${valor_saque} foi efetuado com sucesso!')
        return saldo_atual
    
def realizar_deposito(saldo_atual, valor_deposito): #Função responsavel pelo depósito

    if valor_deposito < 0:
        print('O valor do depósito deve ser maior que 0!')
        return saldo_atual
    saldo_atual += valor_deposito
    print(f'O depósito de R${valor_deposito} foi efetuado com sucesso!')
    return saldo_atual
#--------------------------------

while opcao != 4: # Uso do while para criar um loop ate a opção de saida ser escolhida

    match opcao: # Uso de Match Case para separar o direcionamento de cada opção

        case 1:
            
           consultar_saldo(saldo)

        case 2:
            saque = float(input('Qual valor você deseja sacar? '))
            saldo = realizar_saque(saldo, saque)

        case 3:
            deposito = float(input('Digite o valor do depósito: '))
            saldo = realizar_deposito(saldo, deposito)

        case 4:
            print('Encerrando o sistema...')
            break
    print()
    mostrar_menu()
    opcao = int(input("Qual opção deseja acessar? "))