'''
Created on 9 oct. 2024

@author: DELL
'''

from tema3.materias import Materias
from ed.base import Datos

class BicolaMaterias:
    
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
    
    def __clave(self):
        if not self.__vacia():
            if self.__bicola[self.__ini].clave() > self.__bicola[self.__fin].clave():
                return self.__bicola[self.__ini].clave() + 1
            else:
                return self.__bicola[self.__fin].clave() + 1
        else:
            return 1
    
    def insertar_ini(self):
        if not self.__llena():
            obm = Materias(self.__clave())
            if not self.__vacia():
                self.__fin += 1
                pos  = self.__fin
                while pos > 0:
                    self.__bicola[pos] = self.__bicola[pos - 1]
                    pos -= 1
            else:
                self.__ini = self.__fin = 0
            self.__bicola[self.__ini] = obm
        else:
            print('Bicola de materias llena...')
                    
    def insertar_fin(self):
        if not self.__llena():
            obm = Materias(self.__clave())
            if self.__vacia():
                self.__ini = self.__fin = 0
            else:
                self.__fin += 1
            self.__bicola[self.__fin] = obm
        else:
            print('Bicola de materias llena...')
    
    def extraer_ini(self):
        if not self.__vacia():
            print('Materia extraida del inicio')
            self.__bicola[self.__ini].mostrar()
            for pos in range(self.__fin):
                self.__bicola[pos] = self.__bicola[pos + 1]
            self.__fin -= 1
        else:
            print('Bicola vacia...')
    
    def extraer_fin(self):
        if not self.__vacia():
            print('Materia extraida del final')
            self.__bicola[self.__fin].mostrar()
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