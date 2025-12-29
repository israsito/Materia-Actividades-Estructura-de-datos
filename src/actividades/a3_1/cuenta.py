''' 
Created on 9 oct. 2024

@author: DELL
'''
from ed.base import Datos, Formato

class Cuenta:
    
    def __init__(self, nc):
        self.__nc = nc
        print('Registro de nueva cuenta')
        print(f"No cuenta: {nc}")
        self.__nom = Datos().cadena('Nombre').upper()
        self.__sal = -1
        while self.__sal <= 0:
            self.__sal = Datos().real('Saldo inicial de la cuenta')
        
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.izq(self.__nc, 6)}", end='')
        print(f"| {obf.izq(self.__nom, 25)}", end='')
        print(f"| {obf.izq(obf.mon(self.__sal), 15)} |")
        
    def titulos(self):
        obf = Formato()
        print(f"| {obf.cen('No. C', 6)}", end='')
        print(f"| {obf.cen('NOMBRE', 25)}", end='')
        print(f"| {obf.cen('SALDO', 15)} |")
        
    def nocuenta(self):
        return self.__nc
    
    def saldo(self):
        return  self.__sal
    
    def nsaldo(self, sal):
        self.__sal = sal