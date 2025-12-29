'''
Created on 26 sep. 2024

@author: DELL
'''
from ed.base import Datos


class ColaDS:
    
    def __init__(self):
        self.cola = []
        
        
    '''
    def __vacio(self):
        return not self.cola # regresa el valor negado, al negarlo denuevo en el if regresa el valor normal
                                ya sea cadena vacia o no'''
        
    def insertar(self):
        self.cola.append(Datos().cadena('Nombre de la materia').upper())
        
    def extraer(self):
        if self.cola:
            print(f"Materia extraida {self.cola.pop(0)}")
        else:
            print('Cola de materias vacía...')
            
    def recorrido(self):
        if self.cola:
            print('Materias de la cola:')
            aux = self.cola.copy()
            x = 1
            while aux:
                print(f"[{x}] .- {aux.pop(0)}")
                x += 1
        else:
            print('Cola de materias vacía...')
            
    def buscar(self):
        if self.cola:
            ban = True
            nomb = Datos().cadena('Materia a buscar').upper()
            aux = self.cola.copy()
            x = 1
            while aux:
                nom = aux.pop(0)
                if nomb in nom:
                    if ban:
                        print('Materias encontradas: ')
                        ban = False
                    print(f"[{x}] {nom}")
                x += 1
            if ban:
                print(f"El {nomb} no se encuentra en la cola")
        else:
            print('Cola de matetias vacia...')
            
    def borrar(self):
        if self.cola:
            nom = Datos().cadena('Nombre de la materia a borrar').upper()
            try:
                self.cola.remove(nom)
                print('Materia eliminada')
            except ValueError:
                print(f"Materia {nom} no se encuentra en la cola")
        else:
            print('Cola de materias vacía...')