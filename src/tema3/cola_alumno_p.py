'''
Created on 25 sep. 2024

@author: DELL
'''

from tema3.cola_alumno import ColaAlumno
from ed.base import Menu

def main():
    op = 0
    obc = ColaAlumno()
    obm = Menu('Menu de alumnos', ['insertar', 'extraer', 'recorrido', 'buscar', 'modificar', 'borrar'])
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