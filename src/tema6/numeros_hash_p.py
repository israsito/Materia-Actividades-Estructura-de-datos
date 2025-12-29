'''
Created on 12 dic. 2024

@author: DELL
'''
from tema6.numeros_hash import NumHash  
from ed.base import Datos

def main():
    obh =  NumHash()
    num = None
    while num != 0:
        num = -1
        while num < 0:
            num = Datos().entero('Numero a buscar ([0] para salir)')
        if num == 0:
            break
        obh.buscar(num)

if __name__ == '__main__':
    main()