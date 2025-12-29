'''
Created on 28 ago. 2024

@author: DELL
'''

class Estructura:
    
    def __init__(self):
        self.nt = 0
        self.sue = 0
    
    def set_ntarjeta(self, nt):
        self.nt = nt
        
    def get_ntarjeta(self):
        return self.nt
    
    def set_nombre(self, nom):
        self.nom = nom.upper()
        
    def get_nombre(self):
        return self.nom
    
    def set_puesto(self, pue):
        self.pue = pue
        
    def get_puesto(self):
        return self.pue
    
    def set_sueldo(self, sue):
        self.sue = sue
        
    def get_sueldo(self):
        return self.sue