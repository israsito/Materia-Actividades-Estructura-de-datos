'''
Created on 16 nov. 2024

@author: DELL
'''

from ed.base import Menu
from tema4.arbol_tra import Arbol

def main():
    op = 0
    obm = Menu('Árbol trabajadores', ['insertar', 'extraer', 'recorrido', 'buscar', 'balanceo'])
    oba = Arbol()
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                oba.insertar()
            case 2:
                op1 = 0
                obm1 = Menu('Submenu extraer', ['fusion', 'copiado'])
                while op1 != obm1.salir():
                    match op1 := obm1.opcion():
                        case 1:
                            oba.fusion()
                        case 2:
                            oba.copiado()
            case 3:
                op2 = 0
                obm2 = Menu('Submenu recorrido', ['amplitud', 'profundidad'])
                while op2 != obm2.salir():
                    match op2 := obm2.opcion():
                        case 1:
                            oba.amplitud()
                        case 2:
                            oba.profundidad()
            case 4:
                oba.buscar()
            case 5:
                oba.balanceo()

if __name__ == '__main__':
    main()