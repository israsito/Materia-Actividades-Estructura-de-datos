'''
Created on 29 ago. 2024

@author: DELL
'''

from ed.base import Datos
from actividades.a1_1.empleado import Empleado

class Empleados():
    
    def __init__(self):
        self.le = []
    
    def nuevo(self):
        obe = Empleado()
        self.le.append(obe)
        
    def consulta(self):
        if self.le:
            ban = True
            print('Lista de empleados...')
            for emp in self.le:
                if ban:
                    emp.titulos()
                emp.mostrar()
                ban = False
        else:
            print('No hay empleados registrados...')
            
    def buscar(self):
        if self.le:
            ban = True
            nomb = Datos().cadena('Nombre del empleado a buscar').upper()
            for emp in self.le:
                if nomb in emp.nombre():
                    if ban:
                        print('Empleado(s) encontrado(s)\n')
                        emp.titulos()
                    emp.mostrar()
                    ban = False
            if ban:
                print('Empleado no encontrado...')
        else:
            print('No hay empleados registrados...')
            
            
    def eliminar(self):
        if self.le:
            ban = True
            clv = Datos().entero('Clave del empleado a a eliminar')
            for pos, emp in enumerate(self.le):
                if clv == emp.clave():
                    emp.titulos()
                    emp.mostrar()
                    op = 0
                    while op < 1 or op > 2:
                        op = Datos().entero('Lo eliminamos?\n [1} Sí -- [2] No')
                    if op == 1:
                        del self.le[pos]
                        print('Empleado eliminado...')
                    else:
                        print('NO se elimino...')
                    ban = False                        
                    break  
            if ban:
                print('Empleado no encontrado...')
        else:
            print('No hay empleados registrados...')