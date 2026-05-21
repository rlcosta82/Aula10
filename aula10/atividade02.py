def calcula_multa(e):
    m = e * MULTA
    return m



try:
    LIMITE = 100
    MULTA = 4.00
    peso = float(input('Informe o peso: '))

except ValueError:
    print(f'Informe apenas números.')

except Exception as e:
    print(f'Erro Inesperado: {e}')

else:
    if peso > LIMITE:
        excedente = peso - LIMITE
        vl_multa = calcula_multa(excedente)
        print(f'Excesso de Peso. O valor da multa é: {vl_multa:.2f} ')
    else:
        print(f'Sem multa à pagar. O peso pescado foi {peso:.2f} Kg')

finally:
    print('Programa Encerrado')
    exit()


