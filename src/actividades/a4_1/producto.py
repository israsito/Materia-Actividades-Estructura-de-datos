'''
Created on 14 nov. 2024

@author: DELL
'''
from ed.base import Datos, Formato

class Producto:
    
    def __init__(self, clv, msj=''):
        if clv != 0:
            self.__clv = clv
            print(f"Clave: {clv}")
            self.__nom = Datos().cadena('Nombre').upper()
            self.__pre = 0
            while self.__pre < 1:
                self.__pre = Datos().real('Precio')
            self.__exi = 0
            while self.__exi < 1:
                self.__exi = Datos().entero('Existencia')
        else:
            self.__nom = Datos().cadena(msj).upper()
            
    def mostrar(self):
        obf = Formato()
        print(f"{obf.cen(self.__clv, 10)}", end='')
        print(f"{obf.izq(self.__nom, 25)}", end='')
        print(f"{obf.der(obf.mon(self.__pre), 15)}", end='')
        print(f"{obf.cen(self.__exi, 10)}")
        
    def nombre(self):
        return self.__nom
    
    def clave(self):
        return self.__clv
    
    def existencia(self):
        return self.__exi
    
    def precio(self):
        return self.__pre
    
    def n_precio(self, pre):
        self.__pre = pre
        
    def n_existencia(self, exi):
        self.__exi += exi