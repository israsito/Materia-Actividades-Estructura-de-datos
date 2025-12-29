'''
Created on 9 oct. 2024

@author: DELL
'''
from actividades.a3_1.movimiento import Movimiento
from actividades.a3_1.cuenta import Cuenta
from ed.base import Datos

class PilaCola:
    
    def __init__(self):
        self.__pila = []
        self.__cola = []
        
    def __nocuenta(self):
        if self.__pila:
            return self.__pila[len(self.__cola) - 1].nocuenta() + 1
        else:
            return 1
        
    def __movimientos(self, nc, sal, tipo, op = 0):
        obm = Movimiento(nc, sal, tipo, op)
        self.__cola.append(obm)
    
    def crear(self):
        nc = self.__nocuenta()
        obc = Cuenta(nc)
        self.__pila.append(obc)
        self.__movimientos(nc, obc.saldo(), 'D', 1)
        
    def consulta(self):
        if self.__pila:
            nc = Datos().entero('No. Cuenta a consultar')
            auxp = self.__pila.copy()
            ban = True
            while auxp:
                cue = auxp.pop()
                if nc == cue.nocuenta():
                    cue.titulos()
                    cue.mostrar()
                    auxc = self.__cola.copy()
                    print(f"\nMovimientos de la cuenta {nc}...")
                    while auxc:
                        mov = auxc.pop(0)
                        if nc == mov.nocuenta():
                            if ban:
                                mov.titulos()
                                ban = False
                            mov.mostrar()
                    break
            if ban:
                print(f"La cuenta {nc} no existe...")
        else:
            print('Pila de clientes vacia...')
    
    def deposito(self):
        if self.__pila:
            nc = Datos().entero('No. Cuenta a Hacer un deposito')
            aux = self.__pila.copy()
            ban = True
            pos = len(self.__pila)-1
            while aux:
                cue = aux.pop()
                if nc == cue.nocuenta():
                    self.__movimientos(nc, cue.saldo(), 'D')
                    self.__pila[pos].nsaldo(self.__cola[len(self.__cola)-1].saldo())
                    ban = False
                    break
                pos -= 1
            if ban:
                print(f"La cuenta {nc} no existe...")
        else:
            print('Pila de clientes vacia...')
    
    def retiro(self):
        if self.__pila:
            nc = Datos().entero('No. Cuenta a Hacer un retiro')
            aux = self.__pila.copy()
            ban = True
            pos = len(self.__pila)-1
            while aux:
                cue = aux.pop()
                if nc == cue.nocuenta():
                    self.__movimientos(nc, cue.saldo(), 'R')
                    self.__pila[pos].nsaldo(self.__cola[len(self.__cola)-1].saldo())
                    ban = False
                    break
                pos -= 1
            if ban:
                print(f"La cuenta {nc} no existe...")
        else:
            print('Pila de clientes vacia...')