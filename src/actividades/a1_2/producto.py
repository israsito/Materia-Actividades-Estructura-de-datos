'''
Created on 6 sep. 2024

@author: DELL
'''
from actividades.a1_2.estructura import Estructura
from ed.base import Datos, Formato

class Producto:
    
    def __init__(self, clv):
        self.obe = Estructura()
        obd = Datos()
        self.obe.set_clave(clv)
        print(f"Clave: {self.obe.get_clave()}")
        self.obe.set_nombre(obd.cadena('Nombre'))
        while self.obe.get_existencia() < 0:
            self.obe.set_existencia(obd.entero('Existencia'))
        while self.obe.get_precio_c() < 1:
            self.obe.set_precio_c(obd.real('Precio de compra'))
        while self.obe.get_ganancia() < 20 or self.obe.get_ganancia() > 50:
            self.obe.set_ganancia(obd.entero('Porcentaje de ganancia'))
        gan = self.obe.get_precio_c()*(self.obe.get_ganancia()/100)
        self.obe.set_precio_v(self.obe.get_precio_c() + gan)
        
        
    def titulos(self):
        obf = Formato()
        print(f"| {obf.cen('CLAVE', 7)} ", end='')
        print(f"| {obf.cen('NOMBRE', 30)} ", end='')
        print(f"| {obf.cen('EXIS.', 5)} ", end='')
        print(f"| {obf.cen('P VENTA', 12)} |")
               
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.izq(self.obe.get_clave(), 7)} ", end='')
        print(f"| {obf.izq(self.obe.get_nombre(), 30)} ", end='')
        print(f"| {obf.izq(self.obe.get_existencia(), 5)} ", end='')
        print(f"| {obf.izq(obf.mon(self.obe.get_precio_v()), 12)} | ")
        
    def clave(self):
        return self.obe.get_clave()
    
    def precio_c(self):
        return self.obe.get_precio_c()
    
    def existencia(self):
        return self.obe.get_existencia()