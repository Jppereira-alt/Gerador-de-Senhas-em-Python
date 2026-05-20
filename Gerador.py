import string
import os
import random
def pedir_configuracao ():
    os.system('cls')
    alfabeto = string.ascii_lowercase 

    tamanho = int(input('Qual o tamanho da senha? (em números)\n'))
    resposta = input('Quer incluir maiúsculas? (S/N)\n').upper()
    if resposta == 'S':
        alfabeto += string.ascii_uppercase
    resposta = input('quer incluir números? (S/N)\n').upper()
    if resposta == 'S':
        alfabeto += string.digits
    resposta = input('Quer incluir simbolos? (S/N)\n').upper()
    if resposta == 'S':
        alfabeto += string.punctuation
    
    return tamanho, alfabeto

def gerar_senha(tamanho, alfabeto):
    gerar = random.sample(alfabeto, tamanho)
    gerado =''.join(gerar)
    return gerado

def main():
    tamanho, alfabeto = pedir_configuracao()
    gerarr =gerar_senha(tamanho, alfabeto)
    print ("sua senha é {}".format(gerarr))
main()

