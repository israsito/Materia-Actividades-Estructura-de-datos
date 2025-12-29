'''
Created on 6 sep. 2024

@author: DELL
'''

from actividades.a1_2.producto import Producto
from ed.base import Datos

class Productos:
    
    def __init__(self):
        self.lp = []
        
    def __clv(self):
        if self.lp:
            return self.lp[len(self.lp)-1].clave() + 1
        else:
            return 1
        
    def nuevo(self):
        obp = Producto(self.__clv()) 
        self.lp.append(obp)
        
    def consulta(self):
        if self.lp:
            ban = True
            print('Lista de productos...\n')
            for pro in self.lp:
                if ban:
                    pro.titulos()
                pro.mostrar()
                ban = False
        else:
            print('No hay productos registrados...')
            
    def eliminar(self):
        if self.lp:
            clvb = Datos().entero('Clave de producto a eliminar')
            for pos, pro in enumerate(self.lp):
                if clvb == pro.clave():
                    pro.titulos()
                    pro.mostrar()
                    if pro.existencia() == 0:
                        op = 0
                        while op < 1 or op > 2:
                            op = Datos().entero('Para eliminar el producto presione [1] o no [2] \n')
                        if op == 1:
                            del self.lp[pos]
                            print('Producto eliminado...\n')
                        else:
                            print('El producto no se elimino...\n')
                    else:
                        print('El producto sigue en existencia, no se puede eliminar...\n')
        else:
            print('No hay productos registrados...')
            
    def inversion(self):
        if self.lp:
            inv = 0
            for pro in self.lp:
                inv += (pro.existencia() * pro.precio_c())
            print(f"Inversion total {inv}")
        else:
            print('No hay productos registrados...')
            