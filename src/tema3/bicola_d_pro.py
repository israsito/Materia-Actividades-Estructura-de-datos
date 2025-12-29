'''
Created on 10 oct. 2024

@author: DELL
'''

from tema3.producto import Producto
from ed.base import Datos

class BicolaDinamicaPro:
    
    def __init__(self):
        self.__bicola = []
        
    def __clave(self):
        if self.__bicola():
            if self.__bicola[0].clave() > self.__bicola[len(self.__bicola)-1].clave():
                return self.__bicola[0].clave() + 1
            else:
                return self.__bicola[len(self.__bicola)-1].clave() + 1
        else:
            return 1
        #return 1 if not self.__bicola else self.__bicola[0].clave() + 1 if self.__bicola[0].clave() > self.__bicola[len(self.__bicola)-1].clave() else self.__bicola[len(self.__bicola)-1].clave()
        
    def insertar_ini(self):
        self.__bicola.insert(0, Producto(self.__clave()))
    
    def insertar_fin(self):
        self.__bicola.append(Producto(self.__clave()))
        
    def extraer_ini(self):
        if self.__bicola:
            print('Producto extraido...')
            self.__bicola.pop(0)
        else: 
            print('Bicola de productos vacia...')
    
    def extraer_fin(self):
        if self.__bicola:
            print('Producto extraido...')
            self.__bicola.pop()
        else: 
            print('Bicola de productos vacia...')
    
    def recorrido(self):
        if self.__bicola:
            print('Contenido de la bicola...')
            aux = self.__bicola.copy()
            while aux:
                aux.pop(0).mostrar()
        else:
            print('Bicola de productos vacia...')
    
    def buscar(self):
        if self.__bicola:
            clv = Datos().entero('Clave de producto a buscar')
            ban = True
            aux = self.__bicola.copy()
            while aux:
                obp = aux.pop(0)
                if obp.clave() == clv:
                    print('Producto encontrado:')
                    obp.mostrar()
                    ban = False
                    break
            if ban:
                print(f"El producto con clve {clv} no existe...")
        else:
            print('Bicola de productos vacia...')
    
    def modificar(self):
        if self.__bicola:
            clv = Datos().entero('Clave de producto a modificar')
            ban = True
            aux = []
            while self.__bicola:
                obp = self.__bicola.pop(0)
                if obp.clave() == clv:
                    print('Producto encontrado:')
                    obp.mostrar()
                    obp.modificar()
                    ban = False
                aux.append(obp)
                if not ban:
                    break
            while aux:
                self.__bicola.insert(0, aux.pop(0))
            if ban:
                print(f"El producto con clve {clv} no existe...")
        else:
            print('Bicola de productos vacia...')
    
    def borrar(self):
        if self.__bicola:
            print('Bicola de productos borrada')
            self.__bicola.clear()
        else:
            print('Bicola de productos vacia..')