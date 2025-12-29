'''
Created on 9 oct. 2024

@author: DELL
'''

from actividades.a3_1.pila_cola import PilaCola
from ed.base import Menu

def main():
    op = 0
    obpc = PilaCola()
    obm = Menu('Cuentas y movimientos', ['crear', 'consulta', 'deposito', 'retiro'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                obpc.crear()
            case 2:
                obpc.consulta()
            case 3:
                obpc.deposito()
            case 4:
                obpc.retiro()
    

if __name__ == '__main__':
    main()