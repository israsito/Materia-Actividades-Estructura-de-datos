'''
Created on 10 oct. 2024

@author: DELL
'''

from tema3.bicola_d import BicolaDinamica
from ed.base import Menu

def main():
    op = 0
    obb = BicolaDinamica()
    menu = ['insertar', 'extraer', 'recorrido', 'buscar', 'borrar']
    obm = Menu('Bicola Dinamica ciudades', menu)
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                op1 = 0
                obm1 = Menu(f"submenu {menu[op-1]}", ['inicio', 'final'])
                while op1 != obm1.salir():
                    match op1 := obm1.opcion():
                        case 1:
                            obb.insertar_ini()
                        case 2:
                            obb.insertar_fin()
            case 2:
                op1 = 0
                obm1 = Menu(f"submenu {menu[op-1]}", ['inicio', 'final'])
                while op1 != obm1.salir():
                    match op1 := obm1.opcion():
                        case 1:
                            obb.extraer_ini()
                        case 2:
                            obb.extraer_fin()
            case 3:
                obb.recorrido()
            case 4:
                obb.buscar()
            case 5:
                obb.borrar()
                

if __name__ == '__main__':
    main()

if __name__ == '__main__':
    main()