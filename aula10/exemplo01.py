print('\nMédia Por Funcionários')
print(30*'_')

try:

    #bloco de instruções
    total_produzido = float(input('Informe o total das vendas: '))
    vendedores = float(input('Quantos vendedores: '))

    media_por_vendedores = total_produzido / vendedores
    print(f'Média produzida: {media_por_vendedores}')

except ValueError:
    print('\nErro - Informe apenas números. ')
#-------------------------------------------------------------------------



print('\nMédia Por Funcionários')
print(30*'_')

try: #tente executar

    #bloco de instruções
    total_produzido = float(input('Informe o total das vendas: '))
    vendedores = float(input('Quantos vendedores: '))

    media_por_vendedores = total_produzido / vendedores
    print(f'Média produzida: {media_por_vendedores}')

except ValueError:
    print('\nErro - Informe apenas números. ')

except ZeroDivisionError:
    print('\nErro - Vendedor não pode ser Zero.')
#-------------------------------------------------------------------------



for i in range(3):

    print('\nMédia Por Funcionários')
    print(30*'_')

    try: #tente executar

        #bloco de instruções
        total_produzido = float(input('Informe o total das vendas: '))
        vendedores = float(input('Quantos vendedores: '))

        media_por_vendedores = total_produzido / vendedores
        print(f'Média produzida: {media_por_vendedores}')
# Exceções Múltiplias
    except ValueError:
        print('\nErro - Informe apenas números. ')

    except ZeroDivisionError:
        print('\nErro - Vendedor não pode ser Zero. ')
        
    except KeyboardInterrupt:
        print('\nPrograma encerrado pelo usuário. ')
        exit()