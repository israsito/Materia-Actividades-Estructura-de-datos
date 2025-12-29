'''
Created on 24 oct. 2024

@author: DELL
'''
from ed.base import Datos, FechaHora, Formato

class Banco:
    
    def __init__(self, nc):
        self.__nc = nc
        print('Ingresa los datos de la cuenta...')
        print(f"No. cuenta: {nc}")
        self.__nom = Datos().cadena('NOmbre del cliente').upper()
        self.__fa = FechaHora().fechas()
        self.__sal = 0
        while self.__sal < 1:
            self.__sal = Datos().entero('Deposito inicial')
            
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.izq(self.__nc, 5)}", end='')
        print(f"| {obf.izq(self.__nom, 25)}", end='')
        print(f"| {obf.izq(self.__fa, 10)}", end='')
        print(f"| {obf.izq(obf.mon(self.__sal), 15)} |")
        
    def titulos(self):
        obf = Formato()
        print(f"| {obf.cen('NO. C', 5)}", end='')
        print(f"| {obf.cen('NOMBRE', 25)}", end='')
        print(f"| {obf.cen('Fech. aper', 10)}", end='')
        print(f"| {obf.cen('SALDO', 15)} |")
        
    def nocuenta(self):
        return self.__nc
    
    def nombre(self):
        return self.__nom
    
    def saldo(self):
        return self.__sal
    
    def set_nombre(self, nom):
        self.__nom = nom.upper()