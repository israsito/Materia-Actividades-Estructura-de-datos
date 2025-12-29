'''
Created on 19 sep. 2024

@author: DELL
'''

from tema3.pilad import PilaD
from ed.base import Menu

def main():
    op = 0
    obp = PilaD()
    obm = Menu('Pila dinamica', ['insertar', 'extraer', 'recorrido'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obp.insertar()
            case 2:
                obp.extraer()
            case 3:
                obp.recorrido()
    

if __name__ == '__main__':
    main()