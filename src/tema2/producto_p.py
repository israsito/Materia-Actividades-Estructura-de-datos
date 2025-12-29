'''
Created on 9 sep. 2024

@author: DELL
'''

from tema2.producto import Producto

def main():
    obp = Producto()
    num1, num2 = obp.numero()
    obp.mostrar(obp.multiplicacion(num1, num2))

if __name__ == '__main__':
    main()