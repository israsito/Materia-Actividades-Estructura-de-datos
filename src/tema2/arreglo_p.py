'''
Created on 9 sep. 2024

@author: DELL
'''

from tema2.arreglo import Arreglo

def main():
    oba = Arreglo()
    tam = oba.tamaño() -  1
    oba.iniciar(tam)
    oba.aleatorios(tam)
    oba.mostrar(tam)

if __name__ == '__main__':
    main()