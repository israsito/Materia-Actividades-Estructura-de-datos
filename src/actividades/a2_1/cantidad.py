'''
Created on 13 sep. 2024

@author: DELL
'''

from ed.base import Datos

class Cantidad:
    
    def __init__(self):
        self.dig = '0123456789ABCDEF'
        
    def numero(self):
        num = Datos().entero('Numero a convertir')
        if num < 0:
            self.numero()
        return num
            
    def binario(self, num):
        if num < 2:
            return self.dig[num]
        else:
            return self.binario(num//2) + self.dig[num%2]
        
    def octal(self, num):
        if num < 8:
            return self.dig[num]
        else:
            return self.octal(num//8) + self.dig[num%8]
                
    def hexadecimal(self, num):
        if num < 16:
            return self.dig[num]
        else:
            return self.hexadecimal(num//16) + self.dig[num%16]
    
    def mostrar(self, bina, octa, hexa):
        print(f"Cantidad en binario: {bina}")
        print(f"Cantidad en octal: {octa}")
        print(f"Cantidad en hexadecimal: {hexa}")