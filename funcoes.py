# print (3 + 2 * 7)
# print ((3 + 2) * 7)
# print( 3 + 2 + 7 - 10/ 2)

# declare uma função chamada somar, que dois numeros e retorna a soma deles:

# def somar (numero1 + numero2)
# soma = numero1 + numero2
# return soma

# -----------------------------------------------

def somar (numero1, numero2):
     soma = numero1 + numero2
     return soma
soma = somar (2, 5)
print (soma)

def comprimentar (mensagem):
    return mensagem
resultado = comprimentar ('olá Mundo')
print (resultado)

# ---------------------------------------------
# mesma estrutura, mudamos soma por multiplicação
# alterando + > * 

def multiplicar (numero1, numero2):
    resultado = (numero1 * numero2)
    return resultado
resultado = multiplicar(9, 3)
print (resultado)

# ------------------------------

# alterando novamente, agora * > -

def subtrair (numero1 , numero2):
    resultado =(numero1 - numero2)
    return resultado
resultado = subtrair (32, 8)
print (resultado)


# alterando para divisão - > /

def dividir (numero1, numero2):
     resultado =(numero1 / numero2)
     return resultado
resultado = dividir (20, 4)
print(resultado)
