'''
Created on 26 nov. 2024

@author: DELL
'''
from ed.base import Menu

from tema5.externo import Externo

def main():
    op = 0
    obe = None
    obm = Menu('Ordenamiento interno', ['inicio', 'mezcla directa', 'Mezcla natural'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obe = Externo()
                obe.mostrar()
            case 2:
                if obe:
                    obe.mezla_directa()
                    obe.mostrar()
                    obe = None
                else:
                    print('Entra primero a la opcion 1...')
            case 3:
                if obe:
                    obe.mezcla_natural()
                    obe.mostrar()
                    obe = None
                else:
                    print('Entra primero a la opcion 1...')
    
            
if __name__ == '__main__':
    main()