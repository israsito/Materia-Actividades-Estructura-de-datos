'''
Created on 24 sep. 2024

@author: DELL
'''

from tema3.cola_simple import ColaSimple
from ed.base import Menu

def main():
    obc = ColaSimple()
    op = 0
    obm = Menu('Cola simple', ['insertar', 'extraer', 'recorrido', 'buscar', 'eliminar    '])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obc.insertar()
            case 2:
                obc.extraer()
            case 3:
                obc.recorrido()
            case 4:
                obc.buscar()
            case 5:
                obc.eliminar()

if __name__ == '__main__':
    main()