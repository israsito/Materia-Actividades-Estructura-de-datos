'''
Created on 6 sep. 2024

@author: DELL
'''
from ed.base import Menu
from actividades.a1_2.productos import Productos

def main():
    op = 0
    obp = Productos()
    obm = Menu('Manejo de productos', ['Nuevo', 'consulta', 'Eliminar', 'inversión'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obp.nuevo()
            case 2:
                obp.consulta()
            case 3:
                obp.eliminar()
            case 4:
                obp.inversion()

if __name__ == '__main__':
    main()