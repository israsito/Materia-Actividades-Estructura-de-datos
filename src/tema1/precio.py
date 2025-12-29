'''
Created on 30 ago. 2024

@author: DELL
'''
from ed.base import Datos

def main():
    
    di = Datos().entero('Dirección inicial')
    tam = Datos().entero('Tamaño del arreglo')
    print('Direcciones de memoria...')
    for pos in range (tam):
        dir = di + pos * 24
        print(f"{pos} - {dir}")

if __name__ == '__main__':
    main()