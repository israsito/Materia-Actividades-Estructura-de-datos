'''
Created on 11 sep. 2024

@author: DELL
'''

from tema3.pila import Pila
from ed.base import Menu

def main():
    obp = Pila()
    obm = Menu('Pila estatica', ['insertar', 'extraer', 'recorrido', 'buscar', 'borrar'])
    op = 0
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
                obp.borrar()
    

if __name__ == '__main__':
    main()