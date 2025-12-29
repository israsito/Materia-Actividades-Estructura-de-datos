'''
Created on 2 sep. 2024

@author: DELL
'''
from ed.base import Datos

def main():
    di = Datos().entero('Direccion inicial')
    ren = Datos().entero('No. de renglones')
    col = Datos().entero('No. de columnas')
    td = Datos().entero('Tamaño del tipo de dato')
    print('Direcciones de memoria por columna...')
    for pr in range(ren):
        for pc in range(col):
            dir = di + (ren * pc + pr) * td
            print(f"{dir} \t", end='')
        print()

if __name__ == '__main__':
    main()