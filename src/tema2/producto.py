'''
Created on 9 sep. 2024

@author: DELL
'''

from ed.base import Datos

class Producto:
    
    def numero(self):
        num1 = -1
        while num1 < 0:
            num1 = Datos().entero('Primer numero')
        num2 = -1
        while num2 < 0:
            num2 = Datos().entero('Segundo numero')
        return num1, num2
    
    def multiplicacion(self, num1, num2):
        if num2 == 0:
            return 0
        else:
            return num1 + self.multiplicacion(num1, num2-1)
        
    def mostrar(self, res):
        print(f"El resultado es {res}")