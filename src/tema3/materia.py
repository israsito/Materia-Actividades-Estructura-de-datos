'''
Created on 4 oct. 2024

@author: DELL
'''

class Materia:
    
    def set_clave(self, clv):
        self.__clv = clv
        
    def get_clave(self):
        return self.__clv
    
    def set_nombre(self, nom):
        self.__nom = nom.upper()
        
    def get_nombre(self):
        return self.__nom
    
    def set_creditos(self, cre):
        self.__cre = cre
        
    def get_creditos(self):
        return self.__cre
    
    def set_plan(self, plan):
        self.__plan = plan
        
    def get_plan(self):
        return self.__plan