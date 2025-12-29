'''
Created on 25 sep. 2024

@author: DELL
'''
from ed.base import Datos
from tema1.alumno import Alumno


class ColaAlumno:
    
    def __init__(self):
        tam = 0
        while tam < 1:
            tam = Datos().entero('cantidad de alumnos')
        self.cola = [None for _ in range(tam)]
        self.pos = -1
        
    def __vacia(self):
        return self.pos == -1
    
    def __llena(self):
        return self.pos == len(self.cola)-1
    
    def insertar(self):
        if not self.__llena():
            oba = Alumno()
            self.pos += 1
            self.cola[self.pos] = oba
        else:
            print('Cola de alumnos llena...')
    
    def extraer(self):
        if not self.__vacia():
            print('Alumno extraido')
            self.cola[0].mostrar()
            for x in range(self.pos):
                self.cola[x] = self.cola[x+1]
            self.pos -= 1
        else:
            print('Cola de alumnos vacia...')
    
    def recorrido(self):
        if not self.__vacia():
            print('Alumnos de la cola...')
            for _ in range(self.pos+1):
                oba = self.cola[0]
                oba.mostrar()
                for x in range(self.pos):
                    self.cola[x] = self.cola[x+1]
                self.cola[self.pos] = oba
        else:
            print('Cola de alumnos vacia...')    
                
    def buscar(self):
        if not self.__vacia():
            ban = True
            nom = Datos().cadena('Nombre o apellido a buscar').upper()
            for _ in range(self.pos+1):
                oba = self.cola[0]
                if nom in oba.nombre():
                    if ban:
                        print('Alumnos encontrados...')
                        ban = False
                    oba.mostrar()
                for x in range(self.pos):
                    self.cola[x] = self.cola[x+1]
                self.cola[self.pos] = oba
            if ban:
                print(f"No se encontraron alumnos con el nombre {nom}")
        else:
            print('Cola de alumnos vacia...')    
    
    def modificar(self):
        if not self.__vacia():
            ban = True
            nc = Datos().cadena('No. control a modificar').upper()
            for _ in range(self.pos+1):
                oba = self.cola[0]
                if nc == oba.ncontrol():
                    oba.mostrar()
                    oba.modificar()
                    ban = False
                for x in range(self.pos):
                    self.cola[x] = self.cola[x+1]
                self.cola[self.pos] = oba
            if ban:
                print(f"No se encontraron alumnos con el No. control {nc}")
        else:
            print('Cola de alumnos vacia...')    
    
    def borrar(self):
        