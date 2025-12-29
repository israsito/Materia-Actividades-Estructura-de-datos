'''
Created on 4 nov. 2024

@author: DELL
'''
from ed.base import Menu
from actividades.a4_1.arbol_pro import ArbolProducto

def main():
    op = 0
    obm = Menu('Árbol productos', ['nuevo', 'lista', 'buscar', 'compra', 'venta', 'eliminar', 'balanceo'])
    oba = ArbolProducto()
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                oba.nuevo()
            case 2:
                oba.lista()
            case 3:
                oba.buscar()
            case 4:
                oba.compra()
            case 5:
                oba.venta()
            case 6:
                oba.eliminar()
            case 7:
                oba.balanceo()

if __name__ == '__main__':
    main()