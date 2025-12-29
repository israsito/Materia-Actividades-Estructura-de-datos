'''
Created on 5 sep. 2024

@author: DELL
'''
from ed.base import Datos

class Suma:
    
    def numero(self):
        num = 0
        while num < 1:
            num = Datos().entero('Cual es el numero')
        return num
    
    def suma(self, num):
        if num == 1:
            return 1
        else:
            return num + self.suma(num - 1)
        
    def mostrar(self, res):
        print(f":a suma es {res}")