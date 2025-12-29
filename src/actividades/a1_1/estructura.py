'''
Created on 29 ago. 2024

@author: DELL
'''

class Estructura:
    
    def __init__(self):
        self.clv = 0
        self.hrs = 0
        self.pre = 0
        
    def set_clave(self, clv):
        self.clv = clv
        
    def get_clave(self):
        return self.clv
    
    def set_nombre(self, nom):
        self.nom = nom.upper()
        
    def get_nombre(self):
        return self.nom
    
    def set_horas(self, hrs):
        self.hrs = hrs
        
    def get_horas(self):
        return self.hrs
    
    def set_precio(self, pre):
        self.pre = pre
        
    def get_precio(self):
        return self.pre
        
    def get_sueldo_b(self):
        return self.pre * self.hrs
        
    def get_retencion(self):
        return self.get_sueldo_b() * (16/100)
        
    def get_sueldo_t(self):
        return self.get_sueldo_b() - self.get_retencion()