'''
Created on 22 oct. 2024

@author: DELL
'''

class NodoDoble:
    
    def __init__(self, dato):
        self.__dato = dato
        self.__sig = None
        self.__ant = None
        
    def set_dato(self, dato):
        self.__dato = dato
        
    def get_dato(self):
        return self.__dato
    
    def set_siguiente(self, sig):
        self.__sig = sig
        
    def get_siguiente(self):
        return self.__sig
    
    def set_anterior(self, ant):
        self.__ant = ant
        
    def get_anterior(self):
        return self.__ant