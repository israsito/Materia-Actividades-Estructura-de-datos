'''
Created on 6 sep. 2024

@author: DELL
'''

class Estructura:
    
    def __init__(self):
        self.clv = 0
        self.exi = -1
        self.gan = 0
        self.prec = 0
        
    def set_clave(self, clv):
        self.clv = clv
        
    def get_clave(self):
        return self.clv
    
    def set_nombre(self, nom):
        self.nom = nom.upper()
        
    def get_nombre(self):
        return self.nom
    
    def set_existencia(self, exi):
        self.exi = exi
        
    def get_existencia(self):
        return self.exi
    
    def set_precio_c(self, prec):
        self.prec = prec
        
    def get_precio_c(self):
        return self.prec
    
    def set_ganancia(self, gan):
        self.gan = gan
        
    def get_ganancia(self):
        return self.gan
    
    def set_precio_v(self, prev):
        self.prev = prev
        
    def get_precio_v(self):
        return self.prev