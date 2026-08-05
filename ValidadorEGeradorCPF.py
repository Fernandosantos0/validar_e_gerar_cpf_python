from re import sub
from random import randint

def eSequencia(cpf):
    sequencia = cpf[0] * len(cpf)
    return sequencia == cpf

def digitoVerificador(digitos):
    cpfArray = list(digitos)
    iteracao = len(cpfArray) + 1
    
    total = 0
    for digito in cpfArray:
        total += int(digito) * iteracao
        iteracao -= 1
        
    resto = total % 11
    return '0' if resto < 2 else str(11 - resto) 

def gerarCPF(pontuacao = True):
    # cpfParcial = []
    cpfParcial = ''
    
    i = 0
    while i < 9:
        # cpfParcial.append(randint(0, 9))
        cpfParcial += str(randint(0, 9))
        i += 1
        
    digito1 = digitoVerificador(digitos=cpfParcial)
    digito2 = digitoVerificador(digitos=f'{cpfParcial}{digito1}')
    
    cpfGerado = f'{str(cpfParcial)}{digito1}{digito2}'
    
    if pontuacao:
        return f'\
{cpfGerado[0:3:1]}.\
{cpfGerado[3:6:1]}.\
{cpfGerado[6:9:1]}-\
{cpfGerado[-2::1]}'.strip()
    
    return cpfGerado
    

def validarCPF(cpf = ''):
    cpfLimpo = sub(r'\D', '', cpf)
    
    if(len(cpfLimpo) != 11): return False
    if(eSequencia(cpfLimpo)): return False
    
    cpfParcial = cpfLimpo[:-2:]
    digito1 = digitoVerificador(cpfParcial)
    digito2 = digitoVerificador(f'{cpfParcial}{digito1}')
    
    cpfValidado = f'{cpfParcial}{digito1}{digito2}'
    return cpfLimpo == cpfValidado

print(validarCPF())
print(gerarCPF())
print(gerarCPF(True))
print(gerarCPF(False))