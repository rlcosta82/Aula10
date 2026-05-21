def calcula_imc(p, a):
    i = p / a**2
    return i
    

while True:
    print('\nNovo Cálculo IMC')

    try:
        peso = float(input('Informe o peso: '))
        altura = float(input('Informe a altura: '))
    
    except ValueError:
        print(f'Informe apenas números.')
    
    else:
        imc = calcula_imc(peso, altura)

        print(f'\nIMC: {imc}')


    # Classificação do IMC
        match imc:
            case i if i < 17:
                print('Muito abaixo do peso.')
            case i if i < 18.5:
                print('Abaixo do peso.')
            case i if i < 25:
                print('Peso normal.')
            case i if i < 30:
                print('Acima do peso.')
            case i if i < 35:
                print('Obesidade Grau I.')
            case i if i <= 40:
                print('Obesidade Grau II.')
            case i if i > 40:
                print('Obesidade Grau III.')


# Condição de Parada do Loop
        continuar = input('\nDeseja continuar? [S/N}: ').strip(). upper()[0]
    
        if continuar!= 'S':
            break

    finally:
    print('Programa Encerrado')
    exit()