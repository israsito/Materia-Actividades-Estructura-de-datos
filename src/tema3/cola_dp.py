'''
Created on 26 sep. 2024

@author: DELL
'''

from tema3.producto import Producto
from ed.base import Datos

class ColaDP:
    
    def __init__(self):
        self.cola = []
        
    def __clave(self):
        return self.cola[len(self.cola - 1)].clave() + 1 if self.cola else 1
        
    def insertar(self):
        obp = Producto(self.__clave())
        self.cola.append(obp)
        
    def extraer(self):
        if self.cola:
            print('Producto extraido: ')
            self.cola.pop(0).mostrar()
        else:
            print('Cola de productos vacia...')
            
    def recorrido(self):
        if self.cola:
            print('productos de la cola:')
            aux = self.cola.copy()
            while aux:
                aux.pop(0).mostrar()
            else:
                print('Cola de productos vacia...')
                
    def buscar(self):
        if self.cola:
            nom = Datos().cadena('Nombre del producto a buscar...')
            ban = True
            aux = self.cola.copy()
            while aux:
                obp = aux.pop(0)
                if nom in obp.nombre():
                    if ban:
                        print('Productos encontrados...')
                        ban = False
                    obp.mostrar()
            if ban:
                print(f"EL producto {nom} no existe...")
        else:
            print('Cola de productos vacia...')
            
    def modificar(self):
        if self.cola:
            clv = Datos().entero('Clave del producto a modifcar:')
            ban = True
            for _ in range(len(self.cola)):
                obp = self.cola.pop(0)
                if clv == obp.clave():
                    print('Datos actuales del producto')
                    obp.mostrar()
                    obp.modificar()
                    ban = False
                self.cola.append(obp)
            if ban:
                print(f"El pri=oducto con clave {clv} no existe")
        else:
            print('Cola de productos vacia')
            
    def borrar(self):
        if self.cola:
            clv = Datos().entero('Clave del producto a borrar')
            ban = True
            for _ in range(len(self.cola)):
                obp = self.cola.pop(0)
                if clv == obp.clave():
                    print('Producto eliminado')
                    obp.mostrar()
                    ban = False
                else:
                    self.cola.append(obp)
            if ban:
                print(f"El {clv} no esta el productos")
        else:
            print('Cola de productos vacia')