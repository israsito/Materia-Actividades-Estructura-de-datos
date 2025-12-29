'''
Created on 17 sep. 2024

@author: DELL
'''
from tema3.producto import Producto
from ed.base import Datos

class PilaPro:
    
    def __init__(self):
        self.pila = []
        self.pos = 0
        while self.pos <1:
            self.pos = Datos().entero('Tamaño de la pila')
        self.pila = [None for _ in range(self.pos)]
        self.pos = -1
        
    def __vacia(self):
        return self.pos == -1
    
    def __llena(self):
        return len(self.pila) - 1 == self.pos
    
    def __clave(self):
        return self.pila[self.pos].clave() + 1 if not self.__vacia() else 1
    
    def insertar(self):
        if not self.__llena():
            obp = Producto(self.__clave())
            self.pos += 1
            self.pila[self.pos] = obp
        else:
            print('PIla llena...')
            
    def extraer(self):
        if not self.__vacia():
            print('Producto extraido')
            self.pila[self.pos].mostrar()
            self.pos -= 1
        else:
            print('PIla vacia')
            
    def recorrido(self):
        if not self.__vacia():
            aux = [None for _ in range(len(self.pila))]
            x = -1
            print('Contenido de la pila:')
            while not self.__vacia():
                obp = self.pila[self.pos]
                obp.mostrar()
                x += 1
                aux[x] = obp
                self.pos -= 1
            while x >= 0:
                self.pos += 1
                self.pila[self.pos] = aux[x]
                x -= 1
        else:
            print('PIla Vacia...')
            
    def buscar(self):
        if not self.__vacia():
            nom = Datos().cadena('Producto a buscar').upper()
            ban = True
            aux = [None for _ in range(len(self.pila))]
            x = -1
            while not self.__vacia():
                obp = self.pila[self.pos]
                if nom in obp.nombre(): 
                    if ban:
                        print('Productos encontrados')
                    obp.mostrar()
                    ban = False
                x += 1
                aux[x] = obp
                self.pos -= 1
            while x >= 0:
                self.pos += 1
                self.pila[self.pos] = aux[x]
                x -= 1
        else:
            print('PIla Vacia...')
            
    def modificar(self):
        if not self.__vacia():
            clv = Datos().entero('Clave del producto a modificar')
            ban = True
            aux = [None for _ in range(len(self.pila))]
            x = -1
            while ban:
                obp = self.pila[self.pos]
                if clv == obp.clave():
                    print('Producto encontrado..')
                    obp.mostrar()
                    obp.modificar()
                    ban = False
                x += 1
                aux[x] = obp
                self.pos -= 1
            while x >= 0:
                self.pos += 1
                self.pila[self.pos] = aux[x]
                x -= 1
        else:
            print('PIla Vacia...')
            
    def borrar(self):
        if not self.__vacia():
            while not self.__vacia():
                self.pos -= 1
            print('PIla borrada')
        else:
            print('Pila vacia')