'''
Created on 30 ago. 2024

@author: DELL
'''
from ed.base import Datos

def main():
    di = Datos().entero('Direccion inicial')
    ren = Datos().entero('No. de reglones')
    col = Datos().entero('No. de columnaas')
    nb = Datos().entero('No. de bytes')
    print('Direcciones de memoria por renglon...')
    for pr in range(ren):
        for pc in range(col):
            dir = di + (col * pr + pc) * nb
            print(f"{dir} \t", end='')
        print('')
if __name__ == '__main__':
    main()