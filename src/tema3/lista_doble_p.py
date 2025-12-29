'''
Created on 17 oct. 2024

@author: DELL
'''


from tema3.lista_doble import ListaDoble
from ed.base import Menu

def main():
    obl = ListaDoble()
    op = 0
    m = ['Instertar', 'extraer', 'recorrido', 'buscar', 'modificar', 'borrar']
    s = ['Inicio', 'posicion', 'final']
    obm = Menu('Lista doble', m)
    while op != obm.salir():
        match obm.opcion():
            case 1:
                os = 0
                obs = Menu(m[op-1], s)
                while os != obs.salir():
                    match os := obs.opcion():
                        case 1:
                            obl.insertar_ini()
                        case 2:
                            obl.insertar_pos()
                        case 3:
                            obl.insertar_fin()
            case 2:
                os = 0
                obs = Menu(m[op-1], s)
                while os != obs.salir():
                    match os := obs.opcion():
                        case 1:
                            obl.extraer_ini()
                        case 2:
                            obl.extraer_pos()
                        case 3:
                            obl.extraer_fin()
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