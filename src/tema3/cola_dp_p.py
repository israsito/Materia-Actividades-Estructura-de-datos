'''
Created on 2 oct. 2024

@author: DELL
'''

from tema3.cola_dp import ColaDP
from ed.base import Menu

def main():
    obc = ColaDP()
    op = 0
    obm = Menu('Cola dinamica productos', ['insertar', 'extraer', 'recorrido', 'buscar', 'modificar', 'borrar'])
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
                obc.modificar()
            case 6:
                obc.borrar()

if __name__ == '__main__':
    main()