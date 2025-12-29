'''
Created on 31 ago. 2024

@author: DELL
'''

from ed.base import Menu
from actividades.a1_1.empleados import Empleados

def main():
    op = 0
    obe = Empleados()    
    obm = Menu('Control de empleados', ['Nuevo', 'consulta', 'buscar', 'eliminar'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obe.nuevo()
            case 2:
                obe.consulta()
            case 3:
                obe.buscar()
            case 4:
                obe.eliminar() 
                
if __name__ == '__main__':
    main()