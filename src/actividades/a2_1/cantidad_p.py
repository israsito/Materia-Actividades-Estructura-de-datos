'''
Created on 13 sep. 2024

@author: DELL
'''

from actividades.a2_1.cantidad import Cantidad

def main():
    
    obc = Cantidad()
    num = obc.numero()
    bina = obc.binario(num)
    octa = obc.octal(num)
    hexa = obc.hexadecimal(num)
    obc.mostrar(bina, octa, hexa)
    
if __name__ == '__main__':
    main()