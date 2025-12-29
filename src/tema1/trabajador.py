'''
Created on 28 ago. 2024

@author: DELL
'''
from ed.base import Datos, Formato, Menu
from tema1.estructura import Estructura

class Trabajador:
    
    def __init__(self):
        obd = Datos()
        self.obt = Estructura()
        print('Escribe los datos del trabajador...')
        while self.obt.get_ntarjeta() < 1:
            self.obt.set_ntarjeta(obd.entero('No. tarjeta'))
        self.obt.set_nombre(obd.cadena('Nombre'))
        self.obt.set_puesto(obd.cadena('Puesto'))
        while self.obt.get_sueldo() < 1:
            self.obt.set_sueldo(obd.real('Sueldo'))
            
    def titulos(self):
        obf = Formato()
        print(f"| {obf.cen('NO. T', 5)} | {obf.cen('NOMBRE', 30)} | {obf.cen('PUESTO', 25)} | {obf.cen('SUELDO', 12)} |")
               
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.izq(self.obt.get_ntarjeta(), 5)} | {obf.izq(self.obt.get_nombre(), 30)} | {obf.izq(self.obt.get_puesto(), 25)} | {obf.izq(self.obt.get_sueldo(), 12)} |")
        
    def modificar(self):
        op = 0
        obm = Menu('Modificaciones', ['nombre', 'puesto', 'sueldo'])
        while op != obm.salir():
            match op := obm.opcion():
                case 1:
                    self.obt.set_nombre(obm.obd.cadena('Nuevo nombre'))
                case 2:
                    self.obt.set_puesto(obm.obd.cadena('NUevo puesto'))
                case 3:
                    self.obt.set_sueldo(0)
                    while self.obt.get_sueldo() < 1:
                        self.obt.set_sueldo(obm.obd.real('Nuevo sueldo'))
    
    def ntarjeta(self):
        return self.obt.get_ntarjeta()
    
    def nombre(self):
        return self.obt.get_nombre()
    
    