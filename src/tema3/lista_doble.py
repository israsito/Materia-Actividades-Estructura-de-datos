'''
Created on 22 oct. 2024

@author: DELL
'''

from tema3.nodo_doble import NodoDoble
from ed.base import Datos

class ListaDoble:
    
    def __init__(self):
        self.__ini = None
        self.__fin = None
        
    def __vacia(self):
        return self.__ini == None
    
    def __tamaño(self):
        tam = 0
        if not self.__vacia():
            nvo = self.__ini
            while nvo != None:
                tam += 1
                nvo = nvo.get_siguiente()
        return tam
        
    def insertar_ini(self):
        nvo = NodoDoble(Datos().cadena('Nombre del producto a insertar al inicio').upper())
        if not self.__vacia():
            self.__ini.set_anterior(nvo)
            nvo.set_siguiente(self.__ini)
            self.__ini = nvo
        else:
            self.__ini = self.__fin = nvo
    
    def insertar_pos(self):
        if not self.__vacia():
            pos = 0
            while pos < 1 or pos > self.__tamaño():
                pos = Datos().entero('Posicion donde se insertara el producto...')
            if pos != 1:
                if pos <= self.__tamaño():
                    nvo = NodoDoble(Datos().cadena('Nombre del producto a insertar').upper())
                    act = self.__ini
                    while pos > 1:
                        act = act.get_siguiente()
                        pos -= 1
                    act.get_anterior().set_siguiente(nvo)
                    nvo.set_anterior(act.get_anterior())
                    nvo.set_siguiente(act)
                    act.set_anterior(nvo)
                else:
                    self.insertar_fin()
            else:
                self.insertar_ini()
        else:
            self.insertar_ini()
    
    def insertar_fin(self):
        nvo = NodoDoble(Datos().cadena('Nombre del producto a insertar al final').upper())
        if not self.__vacia():
            self.__fin.set_siguiente(nvo)
            nvo.set_anterior(self.__fin)
            self.__fin = nvo
        else:
            self.__ini = self.__fin = nvo
    
    def extraer_ini(self):
        if not self.__vacia():
            print(f"Producto eliminado {self.__ini.get_dato()}")
            if self.__ini != self.__fin:
                self.__ini = self.__ini.get_siguiente()
                self.__ini.set_anterior(None)
            else:
                self.__ini = self.__fin =  None
        else:
            print('Lista de productos vacia...')
    
    def extraer_pos(self):
        if not self.__vacia():
            pos = 0
            while pos < 1 or pos > self.__tamaño():
                pos = Datos().entero('Posicion dle producto a extraer')
            if pos != 1:
                if pos != self.__tamaño():
                    act = self.__ini
                    while pos > 1:
                        act = act.get_siguiente()
                        pos -= 1
                    print(f"Producto elimindo {act.get_dato()}")
                    act.get_anterior().set_siguiente(act.get_siguiente())
                    act.get_siguiente().set_anterior(act.get_anterior())
                else:
                    self.extraer_ini()
            else:
                self.extraer_fin()
        else:
            print('Lista de productos vacia')
            
    
    def extraer_fin(self):
        if not self.__vacia():
            print(f"Producto eliminado {self.__fin.get_dato()}")
            if self.__ini != self.__fin:
                self.__fin = self.__fin.get_anterior()
                self.__fin.set_siguiente(None)
            else:
                self.__ini = self.__fin =  None
        else:
            print('Lista de productos vacia...')
    
    def recorrido(self):
        if not self.__vacia():
            print('Contenido de la lista:')
            num = 1
            nvo = self.__ini
            while nvo != None:
                print(f"{num} .- {nvo.get_dato()}")
                nvo = nvo.get_siguiente()
                num += 1
        else:
            print('Lista de productos vacia')
    
    def buscar(self):
        if not self.__vacia():
            nom = Datos().entero('Nombre a buscar')
            nvo = self.__ini
            ban = True
            while nvo != None:
                if nom in nvo.get_dato():
                    if ban:
                        print('Productos encontrados')
                        ban = False
                    print(f"{nvo.get_dato()}")
                nvo = nvo.get_siguiente()
            if ban:
                print(f"El producto {nom}, no existe...")
        else:
            print('Lista de productos vacia')
    
    def modificar(self):
        if not self.__vacia():
            pos = 0
            while pos < 1 or pos > self.__tamaño():
                pos = Datos().entero('Posicion del producto a modificar')
            nvo = self.__ini
            while pos > 1:
                nvo = nvo.get_siguiente()
                pos -= 1
            print(f"Producto a modificar {nvo.get_dato()}")
            nvo.set_dato(Datos().cadena('Nuevo nombre'))
        else:
            print('Lista de productos vacia')
    
    def borrar(self):
        if not self.__vacia():
            print('Lista de productos borrada...')
            self.__ini = self.__fin = None
        else:
            print('Lista de productos vacía....')