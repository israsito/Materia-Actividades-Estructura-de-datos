'''
Created on 23 sep. 2024

@author: DELL
'''

from tema3.piladt import PilaDT
from ed.base import Menu

def main():
    op = 0
    obp = PilaDT()
    obm = Menu('Pila dinamica', ['insertar', 'extraer', 'recorrido', 'buscar', 'modificar', 'eliminar'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obp.insertar()
            case 2:
                obp.extraer()
            case 3:
                obp.recorrido()
            case 4:
                obp.buscar()
            case 5:
                obp.modificar()
            case 6:
                obp.eliminar()
    

if __name__ == '__main__':
    main()