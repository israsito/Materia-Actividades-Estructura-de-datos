'''
Created on 3 oct. 2024

@author: DELL
'''

from tema3.cola_circular import ColaCircular
from ed.base import Menu

def main():
    obc = ColaCircular()
    op = 0
    obm = Menu('Cola circular simple', ['insertar', 'extraer', 'recorrido', 'buscar',  'borrar'])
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