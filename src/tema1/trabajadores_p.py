'''
Created on 29 ago. 2024

@author: DELL
'''

from tema1.trabajadores import Trabajadores
from ed.base import Menu

def main():
    op = 0
    obm = Menu('Control de trabajadores', ['nuevo', 'lista', 'buscar', 'modificar', 'eliminar'])
    obt = Trabajadores()
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obt.nuevo()
            case 2:
                obt.lista()
            case 3:
                obt.buscar()
            case 4:
                obt.modificar()
            case 5:
                obt.eliminar()

if __name__ == '__main__':
    main()