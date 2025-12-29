'''
Created on 9 sep. 2024

@author: DELL
'''
from ed.base import Datos

class Factorial:
    
    def numero(self):
        num = Datos().entero('Numero a sacar el factorial')
        if num < 0:
            self.numero()
        return num
    
    def calcular(self, num):
        if num <= 1:
            return 1
        else:
            return num * self.calcular(num-1)
        
    def mostrar(self, res):
        print(f"El factorial es {res}")