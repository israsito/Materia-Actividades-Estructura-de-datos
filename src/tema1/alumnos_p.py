'''
Created on 27 ago. 2024

@author: DELL
'''

from tema1.alumnos import Alumnos
from ed.base import Menu

def main():
    
    oba = Alumnos()
    op = 0
    obm = Menu('control de alumnos', ['nuevo', 'lista', 'buscar', 'modificar', 'eliminar'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                oba.nuevo()
            case 2:
                oba.lista()
            case 3:
                oba.buscar()
            case 4:
                oba.modificar()
            case 5:
                oba.eliminar()
            

if __name__ == '__main__':
    main()