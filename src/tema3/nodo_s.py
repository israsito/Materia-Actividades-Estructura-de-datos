'''
Created on 14 oct. 2024

@author: DELL
'''

class Nodo:
    
    def __init__(self, nom):
        self.__nom = nom.upper()
        self.__sig = None
        
    def set_nombre(self, nom):
        self.__nom = nom.upper()
        
    def get_nombre(self):
        return self.__nom
    
    def set_siguiente(self, sig):
        self.__sig = sig
        
    def get_siguiente(self):
        return self.__sig