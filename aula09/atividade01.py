# Atividade 01 

#O pescador João, que atua na região costeira de Santa Catarina, procurou sua empresa de tecnologia
#para resolver uma necessidade que ele enfrenta no dia a dia. De acordo com o regulamento de pesca do estado, 
#a quantidade máxima permitida de peixes por dia é de 100 quilos. 
#Quando esse limite é ultrapassado, o pescador deve pagar uma multa de 4,00 reais por kg excedente. 
#João precisa de um programa simples que ele possa usar no celular para informar o peso total de peixes pescados no
#dia, e assim verificar se haverá multa ou não. Caso ultrapasse o limite, o sistema deve calcular o valor da multa 
#automaticamente. 

#Requisitos:

#Crie uma função que:

#Receba o peso total de peixes pescados no dia 

#Verifique se houve excesso

#Calcule e retorne o valor da multa, se houver

#Mostre a mensagem correspondente na tela


# def calculo (qtd):
#     qtd * 4




# qtd = float(input('Insira aqui a quantidade pescada:'))

# if qtd > 100:
#     print('Você pagará multa por peso excedente!')
# else:
#     print('Não há multas a pagar! ')


# Correção:

def calcula_multa(e):
    multa = e * MULTA_KG
    return multa


MULTA_KG = 4.00
QUILOS_PERMITIDOS = 100.0

peso_pescado = float(input('Informe o peso: '))

if peso_pescado > QUILOS_PERMITIDOS:
    excedente = peso_pescado - QUILOS_PERMITIDOS
    vl_multa = calcula_multa(excedente)
    print(f'O valor da multa é: {vl_multa}.')
else:
    print('Não há multa a pagar.' )

print('Programa encerrado! ')








