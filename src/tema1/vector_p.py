'''
Created on 2 sep. 2024

@author: DELL
'''

from tema1.vector import Vector
from ed.base import Menu

def main():
    op = 0
    obv = Vector()
    obm = Menu('Vector de eneteros', ['insertar', 'consultar', 'modificar', 'buscar', 'eliminar'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obv.insertar()
            case 2:
                obv.consulta()
            case 3:
                obv.modificar()
            case 4:
                obv.buscar()
            case 5:
                obv.eliminar()

if __name__ == '__main__':
    main()