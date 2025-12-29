'''
Created on 8 oct. 2024

@author: DELL
'''
from ed.base import Datos

class Bicola:
    
    def __init__(self):
        tam = 0
        while tam < 1:
            tam = Datos().entero('Cuál es el tamaño de la bicola')
        self.__bicola = ['' for _ in range(tam)]
        self.__ini = -1
        self.__fin = -1
        
    def __vacia(self):
        return self.__ini == -1
        
    def __llena(self):
        return self.__fin == len(self.__bicola) - 1
    
    def insertar_ini(self):
        if not self.__llena():
            nom = Datos().cadena('Nombre a insertar por el inicio').upper()
            if not self.__vacia():
                self.__fin += 1
                pos  = self.__fin
                while pos > 0:
                    self.__bicola[pos] = self.__bicola[pos - 1]
                    pos -= 1
            else:
                self.__ini = self.__fin = 0
            self.__bicola[self.__ini] = nom
        else:
            print('Bicola llena...')
                    
    def insertar_fin(self):
        if not self.__llena():
            nom = Datos().entero('Nombre a insertar por el final')
            if self.__vacia():
                self.__ini = self.__fin = 0
            else:
                self.__fin += 1
            self.__bicola[self.__fin] = nom
        else:
            print('Bicola llena...')
    
    def extraer_ini(self):
        if not self.__vacia():
            print(f"Nombre extraido {self.__bicola[self.__ini]}")
            for pos in range(self.__fin):
                self.__bicola[pos] = self.__bicola[pos + 1]
            self.__fin -= 1
        else:
            print('Bicola vacia...')
    
    def extraer_fin(self):
        if not self.__vacia():
            print(f"Nombre extraido {self.__bicola[self.__fin]}")
            self.__fin -= 1
        else:
            print('Bicola vacia...')
    
    def recorrido(self):
        if not self.__vacia():
            print('Contenido de la bicola')
            for pos in range(self.__fin + 1):
                print(f"{pos+1} .- {self.__bicola[pos]}")
        else:
            print('Bicola vacia...')
            
    def buscar(self):
        if not self.__vacia():
            ban = True
            nom = Datos().entero('NOmbre o apellido a buscar')
            for pos in range(self.__fin + 1):
                if nom in self.__bicola[pos]:
                    if ban:
                        print('Nombres encontrados')
                        ban = False
                    print(f"{pos+1} .- {self.__bicola[pos]}")
            if ban:
                print(f"El nombre o apellido {nom} no existe")
        else:
            print('Bicola vacia...')
    
    def borrar(self):
        print('Bicola borrada')
        self.__ini = self.__fin = -1