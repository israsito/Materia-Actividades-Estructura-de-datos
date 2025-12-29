'''
Created on 2 sep. 2024

@author: DELL
'''
from ed.base import Datos
from _operator import pos

class Vector:
    
    def __init__(self):
        self.vec = []
        
    def insertar(self):
        self.vec.append(Datos().entero('Número a insertar'))
        
    def consulta(self):
        if self.vec:
            print('Elementos del vector...')
            for p, e in enumerate(self.vec):
                print(f"{p + 1} [ {e} ]")
        else:
            print('no hay datos')
            
    def modificar(self):
        if self.vec:
            pos = 0
            while pos < 1 or pos > len(self.vec):
                pos = Datos().entero('Posicion a modificar')
            self.vec[pos-1] = Datos().entero('Nuevo número')
        else:
            print('No hay datos')
            
    def buscar(self):
        if self.vec:
            ban = True
            nb = Datos().entero('Numero a buscar')
            for p, e in enumerate(self.vec):
                if e == nb:
                    if ban:
                        print('Número encontrado en la o las posiciones:')
                    print(p+1)
                    ban = False
            if ban:
                print('El número no existe')
        else:
            print('No hay datos')
            
    def eliminar(self):
        if self.vec:
            pos = 0
            while pos < 1 or pos > len(self.vec):
                pos = Datos().entero('Posicion del dato a eliminar a eliminar')
            del self.vec[pos-1]
        else:
            print('No hay datos')
            