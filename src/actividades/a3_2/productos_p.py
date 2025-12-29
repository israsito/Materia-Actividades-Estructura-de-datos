'''
Created on 24 oct. 2024

@author: DELL
'''

from actividades.a3_2.productos import ProductosA
from ed.base import Menu

def main():
    obl = ProductosA()
    op = 0
    obm = Menu('Lista doble', ['Instertar', 'extraer', 'recorrido'])
    while op != obm.salir():
        match obm.opcion():
            case 1:
                obl.insertar()
            case 2:
                obl.extraer()
            case 3:
                obl.recorrido()
if __name__ == '__main__':
    main()