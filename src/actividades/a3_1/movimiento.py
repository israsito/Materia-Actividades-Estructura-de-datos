'''
Created on 9 oct. 2024

@author: DELL
'''
from ed.base import Datos, Formato

class Movimiento:
    
    def __init__(self, nc, sal, tipo, op):
        self.__nc = nc
        self.__sal = sal
        self.__tipo = tipo
        if op == 1:
            self.__mon = sal
        else:
            self.__mon = -1
            self.__monto(tipo)
        
    def __monto(self, tipo):
        if tipo == 'D':
            while self.__mon <= 0:
                self.__mon = Datos().real('Monto a depositar')
            self.__sal += self.__mon
        elif tipo == 'R':
            while self.__mon <= 0 or self.__mon > self.__sal:
                self.__mon = Datos().real('Monto a retirar')
            self.__sal -= self.__mon
            
    def titulos(self):
        obf = Formato()
        print(f"| {obf.cen('TIPO', 6)} | {obf.cen('MONTO', 15)} |")
        
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.cen(self.__tipo, 6)} | {obf.izq(obf.mon(self.__mon), 15)} |")
        
    def nocuenta(self):
        return self.__nc
    
    def saldo(self):
        return self.__sal