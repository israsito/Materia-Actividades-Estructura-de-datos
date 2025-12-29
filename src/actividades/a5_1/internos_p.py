'''
Created on 23 nov. 2024

@author: DELL
'''

from actividades.a5_1.internos import Internos
from ed.base import Menu

def main():
    op = 0
    obi = None
    obm = Menu('Ordenamiento interno', ['inicio', 'quicksort', 'radix'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obi = Internos()
            case 2:
                if obi:
                    obi.quicksort()
                else:
                    print('Entra primero a la opcion 1...')
            case 3:
                if obi:
                    obi.radix()
                else:
                    print('Entra primero a la opcion 1...')
                    
if __name__ == '__main__':
    main()
