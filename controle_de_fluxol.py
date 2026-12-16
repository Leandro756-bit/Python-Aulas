    # operadores de comparação
# == , =>, =<, !=, <, >.

print (10 == 10)
print (10 != 10)
print (10 > 11)
print (10 < 11)
print (10<= 15)
print (10 >= 15)
print ('leandr0' == 'leandro')
print('10' == 'dez')
print('10' == 10)

# condicionais
# if else elif
# print (bool(1))

if 10 != 12 :
    print ('entrou no if.' )


    # CINEMA e o filme é para 18 anos
    # se tiver 18 anos, pode entrar
    # se nao tiver 18 anos, somente com acompanhante
    # nao pode entrar
    idade = 17
    acompanhante = False

    if idade >= 18:
        print('liberado sem acompanhante')
    elif acompanhante == True :
        print('somente com acompanhante! ')
    else:
        print ('nao pode entrar')
        

