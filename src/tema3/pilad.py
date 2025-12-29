'''
Created on 19 sep. 2024

@author: DELL
'''

from ed.base import Datos

class PilaD:
    
    def __init__(self):
        self.pila = []
        
    def insertar(self):
        nom = Datos().cadena('Nombre a insertar').upper()
        self.pila.append(nom)
        
    def extraer(self):
        if self.pila:
            print(f"Nombre extraido {self.pila.pop()}")
        else:
            print('Pila vacia...')
            
    def recorrido(self):
        if self.pila:
            print('Nombres de la pila...')
            aux = self.pila.copy()
            while aux:
                print(f"{aux.pop()}")
        else:
            print('Pila vacia...')
            
    def buscar(self):
        if self.pila:
            ban = True
            nom = Datos().cadena('Nombre a buscar').upper()
            aux = self.pila.copy()
            for pos in range(len(aux), 0, -1):
                if nom in aux.pop():
                    if ban:
                        print('Posiciones donde esta el nombre')
                    print(f"{pos}")
                    ban = False
            if ban:
                print(f"{nom} no esta en la pila")
        else:
            print('Pila vacia...')
            
    