'''
Created on 26 sep. 2024

@author: DELL
'''

from tema3.cola_ds import ColaDS
from ed.base import Menu

def main():
    obc = ColaDS()
    op = 0
    obm = Menu('Cola dinamica simple', ['insertar', 'extraer', 'recorrido', 'buscar', 'borrar'])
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
                obc.borrar()

if __name__ == '__main__':
    main()