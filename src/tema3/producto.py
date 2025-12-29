'''
Created on 17 sep. 2024

@author: DELL
'''
from ed.base import Datos, Formato, Menu

class Producto:
    
    def __init__(self, clv):
        obd = Datos()
        self.clv = clv
        print('Escribe los datos del producto...')
        print(f"Clave: {self.clv}")
        self.nom = obd.cadena('Nombre').upper()
        self.exi = -1
        while self.exi < 0:
            self.exi = obd.entero('Existencia')
        self.pre = 0
        while self.pre < 1:
            self.pre = obd.real('Precio')
            
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.der(self.clv, 5)} | {obf.izq(self.nom, 20)} | {obf.izq(self.exi, 8)} | {obf.der(obf.mon(self.pre), 12)} |")
        
    def clave(self):
        return self.clv
    
    def nombre(self):
        return self.nom
    
    def modificar(self):
        op = 0
        obm = Menu('modificar', ['nombre', 'exstencia', 'precio'])
        while op != obm.salir():
            match op := obm.opcion():
                case 1:
                    self.nom = obm.obd.cadena(f"{self.nom}\nNuevo nombre").upper()
                    
                case 2:
                    print(f"{self.exi}")
                    self.exi = -1
                    while self.exi < 0:
                        self.exi = obm.obd.entero('Nueva existencia')
                        
                case 3:
                    print(f"{self.pre}")
                    self.pre = 0
                    while self.pre < 1:
                        self.pre = obm.obd.real('Nuevo precio')