'''
Created on 12 nov. 2024

@author: DELL
'''
from ed.base import Datos, FechaHora, Formato

class Cuenta:
    
    def __init__(self, nc, msj=''):
        if nc != 0:
            print('Escribe los datos de la cuenta:')
            self.__cuenta = nc
            print(f"No. ceunta {nc}")
            self.__nom = Datos().cadena('Nombre').upper()
            self.__fa = FechaHora().fechas()
            print(f"Fecha de apertura {self.__fa}")
            self.__sal = 0
            while self.__sal < 1:
                self.__sal = Datos().real('Saldo inicial')
        else:
            self.__nom = Datos().cadena(msj).upper()
            
    def mostrar(self):
        obf = Formato()
        print(f"{obf.cen(self.__nc, 10)}", end='')
        print(f"{obf.izq(self.__nom, 30)}", end='')
        print(f"{obf.der(self.__fa, 10)}", end='')
        print(f"{obf.der(obf.mon(self.__sal), 15)}")
        
    def titulos(self):
        obf = Formato()
        print(f"{obf.cen('NO CUENTA', 10)}", end='')
        print(f"{obf.cen('NOMBRE', 30)}", end='')
        print(f"{obf.cen('FECHA A', 10)}", end='')
        print(f"{obf.cen('SALDO', 15)}")
        
    def nombre(self):
        return self.__nom
    
    def saldo(self):
        return self.__sal
    
    def movimiento(self, mon):
        self.__sal += mon