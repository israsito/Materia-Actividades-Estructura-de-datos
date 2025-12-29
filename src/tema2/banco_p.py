'''
Created on 9 sep. 2024

@author: DELL
'''

from tema2.banco import Banco

def main():
    obb = Banco()
    obb.mostrar(obb.calculo(obb.deposito(), obb.ganancia(), obb.meses()))

if __name__ == '__main__':
    main()