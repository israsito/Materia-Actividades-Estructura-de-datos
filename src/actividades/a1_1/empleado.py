'''
Created on 29 ago. 2024

@author: DELL
'''

from ed.base import Datos, Formato
from actividades.a1_1.estructura import Estructura

class Empleado:
    
    def __init__(self):
        self.obe = Estructura()
        obd = Datos()
        while self.obe.get_clave() < 1:
            self.obe.set_clave(obd.entero('Clave'))
        self.obe.set_nombre(obd.cadena('Nombre'))
        while self.obe.get_horas() < 8 or self.obe.get_horas() > 45:
            self.obe.set_horas(obd.entero('Horas trabajadas a la semana'))
        while self.obe.get_precio() < 1:
            self.obe.set_precio(obd.real('Precio por hora'))
                        
    def titulos(self):
        obf = Formato()
        print(f"| {obf.cen('CLAVE', 7)} ", end='')
        print(f"| {obf.cen('NOMBRE', 30)} ", end='')
        print(f"| {obf.cen('HORAS', 5)} ", end='')
        print(f"| {obf.cen('PRECIO', 12)} ", end='')
        print(f"| {obf.cen('S. BASE', 12)} ", end='')
        print(f"| {obf.cen('RETEN', 12)} ", end='')
        print(f"| {obf.cen('S. TOTAL', 12)} |")
               
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.izq(self.obe.get_clave(), 7)} ", end='')
        print(f"| {obf.izq(self.obe.get_nombre(), 30)} ", end='')
        print(f"| {obf.izq(self.obe.get_horas(), 5)} ", end='')
        print(f"| {obf.izq(obf.mon(self.obe.get_precio()), 12)} ", end='')
        print(f"| {obf.izq(obf.mon(self.obe.get_sueldo_b()), 12)} ", end='')
        print(f"| {obf.izq(obf.mon(self.obe.get_retencion()), 12)} ", end='')
        print(f"| {obf.izq(obf.mon(self.obe.get_sueldo_t()), 12)} |")
        
    def clave(self):
        return self.obe.get_clave()
    
    def nombre(self):
        return self.obe.get_nombre()