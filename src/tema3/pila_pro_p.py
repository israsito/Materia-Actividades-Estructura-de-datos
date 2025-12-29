'''
Created on 18 sep. 2024

@author: DELL
'''

from ed.base import Menu
from tema3.pila_pro import PilaPro

def main():
    
    op = 0
    obm = Menu('Pila de productos', ['insertar', 'Extraer', 'recorrido', 'buscar', 'modificar', 'eliminar'])
    obp = PilaPro()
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
                obp.borrar()
    
if __name__ == '__main__':
    main()