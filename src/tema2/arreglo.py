'''
Created on 9 sep. 2024

@author: DELL
'''
from ed.base import Datos
import random

class Arreglo:
    
    def __init__(self):
        self.vec = []
        
    def tamaño(self):
        tam = Datos().entero('Tamaño del vector')
        if tam < 1:
            tam = self.tamaño()
        return tam
    
    def iniciar(self, tam):
        if tam > 0:
            self.iniciar(tam-1)
        self.vec.append(0)
        
    def aleatorios(self, tam):
        if tam > 0:
            self.aleatorios(tam-1)
        self.vec[tam] = random.randint(1, 10)
        
    def mostrar(self, tam):
        if tam > 0:
            self.mostrar(tam-1)
        print(f"[{self.vec[tam]}]")