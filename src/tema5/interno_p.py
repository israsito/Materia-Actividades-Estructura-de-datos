'''
Created on 15 nov. 2024

@author: DELL
'''

from tema5.interno import Interno
from ed.base import Menu

def main():
    op = 0
    obi = None
    obm = Menu('Ordenamiento interno', ['inicio', 'burbuja', 'burbuja mejorada', 'quicksort', 'shellsort', 'radix', 'python'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obi = Interno()
                obi.aleatorios()
                obi.mostrar()
            case 2:
                if obi:
                    obi.burbuja()
                    obi.mostrar()
                else:
                    print('Entra primero a la opcion 1...')
            case 3:
                if obi:
                    obi.burbujam()
                    obi.mostrar()
                else:
                    print('Entra primero a la opcion 1...')
            case 4:
                if obi:
                    obi.quicksort()
                    obi.mostrar()
                else:
                    print('Entra primero a la opcion 1...')
            case 5:
                if obi:
                    obi.shellsort()
                    obi.mostrar()
                else:
                    print('Entra primero a la opcion 1...')
            case 6:
                if obi:
                    obi.radix()
                    obi.mostrar()
                else:
                    print('Entra primero a la opcion 1...')
            case 7:
                if obi:
                    obi.python()
                    obi.mostrar()
                else:
                    print('Entra primero a la opcion 1...')
            
if __name__ == '__main__':
    main()