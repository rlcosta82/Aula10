print('''
====================
  Caixa Eletrõnico

''')

try:
    saldo = 1000
    saque = float(input('Informe o valor do saque: '))


except ValueError:
        print(f'Informe apenas números.')

except KeyboardInterrupt:
        print('Encerrado pelo usuário')

else:
    if saque > saldo:
        print('\nSaldo Insuficiente.')
    
    elif saque < 10:
        print('O valor precisa ser a partir de R$ 10')
    
    else:
        saldo -= saque
        print('\nSaque realizado')
        print(f'Saldo restante de R$ {saldo}')

finally:
    print('Operação Encerrada')
    exit()







# print('\nSaque')
# print(30*'_')

# saldo = 1000

# try:
#     print(f'Valor disponível para saque: {saldo}')

#     saque = float(input('Informe o valor do saque: '))

#     if saque <= 0:
#         print('Valor indisponível. ')
    
#     elif saque <= saldo:
#         saldo_novo = saldo - saque
#         print (f'Valor sacado: {saque}')
#         print (f'Valor saldo atual: {saldo_novo}')
#     else saque < 1000:
#         print(f'Saldo insuficiente.')








    
    
