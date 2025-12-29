'''
Created on 23 sep. 2024

@author: DELL
'''
from ed.base import Datos

class ColaSimple:
    
    def __init__(self):
        tam = 0
        while tam < 1:
            tam = Datos().entero('Cual es el tamaño de tu COLA????')
        self.cola = ['' for _ in range(tam)]
        self.ind = -1
        
    def __vacia(self):
        return self.ind == -1
    
    def __llena(self):
        return self.ind == len(self.cola) - 1
    
    def insertar(self):
        if not self.__llena():
            self.ind += 1
            self.cola[self.ind] = Datos().cadena('Nombre a insertar').upper()
        else:
            print('Cola llena...')
            
    def extraer(self):
        if not self.__vacia():
            print(f"Nombre extraido {self.cola[0]}")
            for x in range(len(self.cola)-1):
                self.cola[x] = self.cola[x+1]
            self.ind -= 1
        else:
            print('Cola vacia...')
            
    def recorrido(self):
        if not self.__vacia():
            print('Nombres de la cola...')
            aux = ['' for _ in range(len(self.cola))]
            x = 0
            while not self.__vacia():
                nom = self.cola[0]
                print(f"{nom}")
                for y in range(self.ind):
                    self.cola[y] = self.cola[y + 1]
                aux[x] = nom
                self.ind -= 1
                x += 1
            for y in range(x):
                self.ind += 1
                self.cola[self.ind] = aux[y]
        else:
            print('Cola vacia...')
                
    def buscar(self):
        if not self.__vacia():
            nomb = Datos().cadena('Nombre a buscar').upper()
            aux = ['' for _ in range(len(self.cola))]
            x = 0
            ban = True
            while not self.__vacia():
                nom = self.cola[0]
                if nomb in nom:
                    if ban:
                        print('Nombres encontrados.......')
                    print(f"{x+1} .- {nom}")
                    ban = False
                for y in range(self.ind):
                    self.cola[y] = self.cola[y + 1]
                aux[x] = nom
                self.ind -= 1
                x += 1
            for y in range(x):
                self.ind += 1
                self.cola[self.ind] = aux[y]
            if ban:
                print(f"{nomb} no se encontro...")
        else:
            print('Cola vacia...')
            
    def eliminar(self):
        if not self.__vacia():
            nomb = Datos().cadena('Nombre a borrar').upper()
            aux = ['' for _ in range(len(self.cola))]
            x = 0
            ban = True
            while not self.__vacia():
                nom = self.cola[0]
                if nomb == nom:
                    print('NOMBRE BORRADO')
                    print(f"{nom}")
                    ban = False
                else:
                    aux[x] = nom
                    x += 1
                for y in range(self.ind):
                    self.cola[y] = self.cola[y + 1]
                self.ind -= 1
            for y in range(x):
                self.ind += 1
                self.cola[self.ind] = aux[y]
            if ban:
                print(f"{nomb} no se encontro......")
        else:
            print('Cola vacia...')