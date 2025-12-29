'''
Created on 28 oct. 2024

@author: DELL
'''
from ed.base import Menu
from tema3.lista_sc import ListaSC

def main():
    op = 0
    obm = Menu('LIsta ciecular simple', ['Insertar', 'extraer', 'reorrido', 'buscar', 'modificar', 'borrar'])
    obl = ListaSC()
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obl.insertar()
            case 2:
                obl.extraer()
            case 3:
                obl.recorrido()
            case 4:
                obl.buscar()
            case 5:
                obl.modificar()
            case 6:
                obl.borrar()

if __name__ == '__main__':
    main()