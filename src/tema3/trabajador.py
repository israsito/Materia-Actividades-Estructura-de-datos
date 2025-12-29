'''
Created on 20 sep. 2024

@author: DELL
'''

from ed.base import Datos, Formato, Menu


class Trabajador:
    
    def __init__(self, nt, msj = ''):
        if nt != 0:
            self.nt = nt
            obd = Datos()
            print('Escribe los datos del trabajador')
            print(f"No. tarjeta {self.nt}")
            self.nom = Datos().cadena('Nombre').upper()
            self.sue = 0
            while self.sue < 1:
                self.sue = obd.real('Sueldo')
        else:
            self.__nom = Datos().entero(msj).upper()
            
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.der(self.nt, 5)} | {obf.izq(self.nom, 30)} | {obf.der(obf.mon(self.sue), 12)} |")
        
    def titulos(self):
        obf = Formato()
        print(f"| {obf.cen('No. T', 5)} | {obf.cen('NOMBRE', 30)} | {obf.cen('SUELDO', 12)} |")
        
    def nombre(self):
        return self.nom
    
    def notarjeta(self):
        return self.nt
    
    def modificar(self):
        op = 0
        obm = Menu('Modificaciones', ['nombre', 'sueldo'])
        while op != obm.salir():
            match op := obm.opcion():
                case 1:
                    self.nom = obm.obd.cadena('Nuevo nombre').upper()
                case 2:
                    self.sue = 0
                    while self.sue < 1:
                        self.sue = obm.obd.real('Nuevo sueldo')