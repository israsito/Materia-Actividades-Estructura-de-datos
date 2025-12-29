'''
Created on 18 oct. 2024

@author: DELL
'''

class NodoSimple:
    
    def __init__(self, dato):
        self.__dato = dato
        self.__sig = None
        
    def get_dato(self):
        return self.__dato
    
    def set_dato(self, dato):
        self.__dato = dato
        
    def get_siguiente(self):
        return self.__sig
    
    def set_siguiente(self, sig):
        self.__sig = sig 