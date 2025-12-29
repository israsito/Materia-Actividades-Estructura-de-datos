'''
Created on 27 ago. 2024

@author: DELL
'''
from tema1.alumno import Alumno
from ed.base import Datos

class Alumnos:
    
    def __init__(self):
        self.alu = []
    
    def nuevo(self):
        oba = Alumno()
        self.alu.append(oba)
        
    def lista(self):
        if self.alu:
            print('Lista de alumnos...')
            for a in self.alu:
                a.mostrar()
        else:
            print('No hay alumnos...')
            
    def buscar(self):
        if self.alu:
            nc = Datos().cadena('No control del alumno a buscar')
            ban = True
            for a in self.alu:
                if a.ncontrol() == nc:
                    print('Alumno encontrado...')
                    a.mostrar()
                    ban = False
                    break
            if ban:
                print('El alumno no existe...')
        else:
            print('no hay alumnos...')
            
    def modificar(self):
        if self.alu:
            nc = Datos().cadena('No control del alumno a modificar')
            ban = True
            for a in self.alu:
                if a.ncontrol() == nc:
                    a.mostrar()
                    a.modificar()
                    ban = False
                    break
            if ban:
                print('El alumno no existe...')
        else:
            print('no hay alumnos...')
        
    def eliminar(self):
        if self.alu:
            nc = Datos().cadena('No control del alumno a eliminar')
            ban = True
            for pos, a in enumerate(self.alu):
                if a.ncontrol() == nc:
                    a.mostrar()
                    del self.alu[pos]
                    ban = False
                    break
            if ban:
                print('El alumno no existe...')
        else:
            print('no hay alumnos...')
            