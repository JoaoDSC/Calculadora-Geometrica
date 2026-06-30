import math

def hipotenusa(c1,c2):
    c1=math.pow(c1,2)
    c2=math.pow(c2,2)

    soma_dos_quadrados = c1 + c2
    raiz = math.sqrt(soma_dos_quadrados)

    return raiz

def perimetro(c1,c2):
    h = hipotenusa(c1,c2)

    return h+c1+c2

def area(base,altura):
    calculo_area = (base * altura) / 2

    return calculo_area

while True:  
 escolha=int(input('\n===== CALCULADORA DE TRIÂNGULOS =====\n1 - Calcular hipotenusa\n2 - Calcular perímetro\n3 - Calcular área\n4 - Sair\n'))
 
 if escolha ==  1: 
  print('\n===== Calculo da Hipotenusa =====\n')
 
  c1=float(input('Digite o Valor do Cateto Oposto: '))
  c2=float(input('Digite o Valor do Cateto Adjacente: '))
 
  print(f'\nA Hipotenusa é {hipotenusa(c1,c2)}\n')
 
 elif escolha == 2:
    print('\n===== Calculo da Perímetro =====\n')
 
    c1=float(input('Digite o Valor do Cateto Oposto: '))
    c2=float(input('Digite o Valor do Cateto Adjacente: '))
 
    print(f'\nA Perímetro é {perimetro(c1,c2)}\n')
 
 elif escolha == 3:
    print('\n===== Calculo da Área =====\n')
 
    altura = float(input('Digite o Valor da Altura: '))
    base = float(input('Digite o Valor da Base: '))
 
    print(f'\nA Área é {area(base,altura)}')
 
 elif escolha == 4:
    print('\nSaindoooo\n')    
    break
 
 else:
    print('\nINVALIDO\n')   


   