'''
Created on 10 oct. 2024

@author: DELL
'''
from ed.base import Datos

class BicolaDinamica:
    
    def __init__(self):
        self.__bicola = []
    
    def insertar_ini(self):
        nom = Datos().cadena('Nombre de la ciudad a insertar por el inicio').upper()
        self.__bicola.insert(0, nom)
        
    def insertar_fin(self):
        nom = Datos().cadena('Nombre de la ciudad a insertar por el final').upper()
        self.__bicola.append(nom)
        
    def extraer_ini(self):
        if self.__bicola:
            nom = self.__bicola.pop(0)
            print(f"Ciudad extraida del inicio {nom}")
        else:
            print('Bicola de ciudades vacia...')
    
    def extraer_fin(self):
        if self.__bicola:
            nom = self.__bicola.pop()
            print(f"Ciudad extraida del final {nom}")
        else:
            print('Bicola de ciudades vacia...')
            
    def recorrido(self):
        if self.__bicola:
            aux = self.__bicola.copy()
            print('Contenido de la bicola')
            while aux:
                print(f"{aux.pop(0)}")
        else:
            print('Bicola de ciudades vacia...')
            
    def buscar(self):
        if self.__bicola:
            nomb = Datos().cadena('Ciudad a buscar').upper()
            ban = True
            aux = self.__bicola.copy()
            print('Contenido de la bicola')
            while aux:
                nom = aux.pop(0)
                if nomb in nom:
                    if ban:
                        print('Ciudades encontradas...')
                        ban = False
                    print(f"{nom}")
            if ban:
                print(f"Ciudad {nomb} no encontrada...")
        else:
            print('Bicola de ciudades vacia...')
            
    def borrar(self):
        if self.__bicola:
            print('Bicola de ciudades eliminada...')
            self.__bicola.clear()
        else:
            print('Bicola de ciudades vacia...')