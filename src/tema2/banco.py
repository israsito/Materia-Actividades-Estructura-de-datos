'''
Created on 9 sep. 2024

@author: DELL
'''
from ed.base import Datos, Formato

class Banco:
    
    def deposito(self):
        dep = Datos().real('Cantidad depositada')
        if dep < 1:
            dep = self.deposito()
        return dep
    
    def ganancia(self):
        gan = Datos().entero('Porcentaje de ganancia')
        if gan < 1 or gan > 100:
            gan = self.ganancia()
        return gan / 100 + 1
    
    def meses(self):
        mes = Datos().entero('Meses')
        if mes < 0:
            mes = self.meses()
        return mes
    
    def calculo(self, dep, gan, mes):
        if mes == 0:
            return dep
        else:
            return gan * self.calculo(dep, gan, mes-1)
        
    def mostrar(self, res):
        print(f"El saldo de la cuenta es {Formato().mon(res)}")