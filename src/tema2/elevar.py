'''
Created on 5 sep. 2024

@author: DELL
'''
from ed.base import Datos

class Elevar:
    
    def numero(self):
        num = Datos().entero('Cual es el numero')
        return num
    
    def potencia(self):
        pot = -1
        while pot < 0:
            pot = Datos().entero('Cual es la potencia')
        return pot
            
    def elevar(self, num, pot):
        if pot == 0:
            return 1
        else:
            return num * self.elevar(num, pot-1)
       
    def mostrar(self, res):
        print(f"el resultado de le elevacion es {res}")