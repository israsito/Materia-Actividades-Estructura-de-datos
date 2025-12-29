'''
Created on 7 oct. 2024

@author: DELL
'''

from ed.base import Datos
from tema3.materias import Materias

class ColaCircular:
    
    def __init__(self):
        tam = 0
        while tam < 1:
            tam = Datos().entero('Cual es el tipo de dato de la cola')
        self.__cola = [None for _ in range(tam)]
        self.__ini = self.__fin = -1
        
    def __vacia(self):
        return self.__ini == -1
    
    def __llena(self):
        return self.__ini == 0 and self.__fin == len(self.__cola) - 1 or self.__ini - 1 == self.__fin
    
    def insertar(self):
        if not self.__llena():
            clv = self.__cola[self.__fin].clave() + 1 if not self.__vacia() else 1 
            obm = Materias(clv)
            if self.__vacia():
                self.__ini = self.__fin = 0
            elif self.__fin + 1 == len(self.__cola):
                self.__fin = 0
            else:
                self.__fin += 1
            self.__cola[self.__fin] = obm
        else:
            print('Cola circular llena...')
            
    def extraer(self):
        if not self.__vacia():
            print('Materia extraida...')
            self.__cola[self.__ini].mostrar()
            if self.__ini == self.__fin:
                self.__ini = self.__fin = -1
            elif self.__ini == len(self.__cola) - 1:
                self.__ini = 0
            else:
                self.__ini += 1
        else:
            print('Cola circular vacia...')
            
    def recorrido(self):
        if not self.__vacia():
            print('Datos de las materias de la cola circlar...')
            pos = self.__ini
            while pos % len(self.__cola) != self.__fin:
                print(f"{pos + 1}\t", end='')
                self.__cola[pos].mostrar()
                pos += 1
            print(f"{pos + 1}\t", end='')
            self.__cola[pos].mostrar()
        else:
            print('Cola circular vacia...')
                                
    def buscar_clave(self):
        if not self.__vacia():
            clv = Datos().entero('Clave de la materia a buscar...')
            pos = self.__ini
            ban = True
            while pos % len(self.__cola) != self.__fin:
                if self.__cola[pos].clave() == clv:
                    print('Materia econtrada')
                    self.__cola[pos].mostrar()
                    ban = False
                    break
                pos += 1
            if ban:
                if self.__cola[pos].clave() == clv:
                    print('Materia encontrada')
                    self.__cola[pos].mostrar()
                else:
                    print(f"La materia con clave {clv} no existe")
        else:
            print('Cola circular vacia...')
    
    def buscar_plan(self):
        if not self.__vacia():
            plan = Datos().entero('PLan de la materia a buscar...')
            pos = self.__ini
            ban = True
            while pos % len(self.__cola) != self.__fin:
                if self.__cola[pos].plan() == plan:
                    print('Materia econtrada')
                    self.__cola[pos].mostrar()
                    ban = False
                    break
                pos += 1
            if ban:
                if self.__cola[pos].plan() == plan:
                    print('Materia encontrada')
                    self.__cola[pos].mostrar()
                else:
                    print(f"La materia con plan {plan} no existe")
        else:
            print('Cola circular vacia...')
    
    def modificar(self):
        pass
    
    def borrar(self):
        pass