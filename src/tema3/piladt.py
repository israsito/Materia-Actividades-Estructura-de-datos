'''
Created on 20 sep. 2024

@author: DELL
'''

from tema3.trabajador import Trabajador
from ed.base import Datos

class PilaDT:
    
    def __init__(self):
        self.pila = []
        
    def __notarjeta(self):
        return self.pila[len(self.pila) - 1].notarjeta() + 1 if self.pila else 1
    
    def insertar(self):
        obt = Trabajador(self.__notarjeta())
        self.pila.append(obt)
        
    def extraer(self):
        if self.pila:
            obt = self.pila.pop()
            obt.titulos()
            obt.mostrar()
        else:
            print('Pila vacia...')
            
    def recorrido(self):
        if self.pila:
            aux = self.pila.copy()
            ban = True
            while aux:
                obt = aux.pop()
                if ban:
                    obt.titulos()
                    ban = False
                obt.mostrar()
        else:
            print('Pila vacia')
            
    def buscar(self):
        if self.pila:
            na = Datos().cadena('Nombre o apellido a buscar').upper()
            ban = True
            aux = self.pila.copy()
            while aux:
                obt = aux.pop()
                if na in obt.nombre():
                    if ban:
                        obt.titulos()
                    obt.mostrar()
                    ban = False
            if ban:
                print(f"El {na} no esta en la pila")
        else:
            print('PIla vacia....')
            
    def modificar(self):
        if self.pila:
            nt = Datos().entero('No. tarjeta del trabajador a modificar')
            ban = True
            aux = []
            while self.pila:
                obt = self.pila.pop()
                if obt.notarjeta() == nt:
                    obt.titulos()
                    obt.mostrar()
                    obt.modificar()
                    aux.append(obt)
                    ban = False
                    break
                aux.append(obt)
            if ban:
                print(f"El {nt} no esta en la pila...")
            while aux:
                self.pila.append(aux.pop())
        else:
            print('Pila vacia...')
    
    def eliminar(self):
        if self.pila:
            nt = Datos().entero('No. tarjeta del trabajador a modificar')
            ban = True
            aux = []
            while self.pila:
                obt = self.pila.pop()
                if obt.notarjeta() == nt:
                    obt.titulos()
                    obt.mostrar()
                    print('Trabajador eliminado')
                    ban = False
                    break
                aux.append(obt)
            if ban:
                print(f"El {nt} no esta en la pila...")
            while aux:
                self.pila.append(aux.pop())
        else:
            print('Pila vacia...')