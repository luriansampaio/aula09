nome = (input('Como você se chama? '))

altura = float(input('Digite a sua altura: '))
peso = float(input('Digite aqui o seu peso: '))

imc = peso / altura * altura
print(imc)


match imc: 
    case i if i <= 16.9:
        print(f'{nome}, você está muito abaixo do peso! ') 

    case i if i <= 17  == 18.4:
        print(f'{nome}, você está abaixo do peso!')

    case i if i <= 18.5 == 24.9:
        print(f'{nome}, você está no seu peso ideal!' )

    case i if i <= 25 ==  29.9:
        print(f'{nome}, você está acima do peso! ')

    case i if i <= 30 == 34.9:
        print(f'{nome}, você está com obesidade grau I!' )

    case i if i  <= 35 == 40:
        print(f'{nome}, você está com obesidade grau II!' )

    case i if i >= 40:
        print(f'{nome}, você está com obesidade grau III!' )

