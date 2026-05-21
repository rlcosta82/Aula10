print('\nMédia Por Funcionários')
print(30*'_')

try:
    #bloco de instruções
    total_produzido = float(input('Informe o total das vendas: '))
    vendedores = float(input('Quantos vendedores: '))

    media_por_vendedores = total_produzido / vendedores
    
# Exceções Múltiplias
except (ValueError, TypeError):
    print('\nErro - Informe os dados corretos. ')

except ZeroDivisionError:
    print('\nErro - Vendedor não pode ser Zero.')

else:
    print('\nDentro do Else: ')
    print(f'Média produzida: {media_por_vendedores}')

finally:
    print('Programa finalizado! ')
#----------------------------------------------------------------------




print('\nMédia Por Funcionários')
print(30*'_')

try:
    #bloco de instruções
    total_produzido = float(input('Informe o total das vendas: '))
    vendedores = float(input('Quantos vendedores: '))

    media_por_vendedores = total_produzido / vendedores
    
# Exceções Múltiplias
except Exception as e:
    print(f'\nErro - Inesperado! {e} ')


else:
    print('\nDentro do Else: ')
    print(f'Média produzida: {media_por_vendedores}')

finally:
    print('Programa finalizado! ')
#----------------------------------------------------------------------