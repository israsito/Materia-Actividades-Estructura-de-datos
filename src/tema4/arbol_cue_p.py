'''
Created on 15 nov. 2024

@author: DELL
'''
from ed.base import Menu
from tema4.arbol_cue import ArbolCue

def main():
    op = 0
    obm = Menu('Árbol cuentas', ['insertar', 'recorrido', 'extraer', 'buscar', 'deposito', 'retiro', 'balanceo'])
    oba = ArbolCue()
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                oba.insertar()
            case 2:
                oba.recorrido()
            case 3:
                oba.extraer()
            case 4:
                oba.buscar()
            case 5:
                oba.deposito()
            case 6:
                oba.retiro()
            case 7:
                oba.balanceo()

if __name__ == '__main__':
    main()