'''
Created on 12 nov. 2024

@author: DELL
'''

class Nodo:
    
    def __init__(self, dato):
        self.__pad = None
        self.__dato = dato
        self.__izq = None
        self.__der = None
        
    def set_pad(self, pad):
        self.__pad = pad
        
    def get_pad(self):
        return self.__pad
    
    def set_dato(self, dato):
        self.__dato = dato
        
    def get_dato(self):
        return self.__dato
    
    def set_izq(self, izq):
        self.__izq = izq
        
    def get_izq(self):
        return self.__izq
    
    def set_der(self, der):
        self.__der = der
        
    def get_der(self):
        return self.__der