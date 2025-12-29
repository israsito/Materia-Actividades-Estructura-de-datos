'''
Created on 14 oct. 2024

@author: DELL
'''
from tema3.nodo_s import Nodo
from ed.base import Datos
from tema3.nodo_simple import NodoSimple
from tema1.trabajador import Trabajador

class Lista:
    
    def __init__(self):
        self.__ini = None
        self.__fin = None
        
    def __vacia(self):
        return self.__ini == None
    
    def __tamaño(self):
        con = 0
        nvo = self.__ini
        while nvo != None:
            con += 1
            nvo = nvo.get_siguiente()
        return con
    
    def insertar_ini(self):
        nvo = Nodo(Datos().cadena('Nuevo nombre'))
        if not self.__vacia():
            self.__ini = self.__fin = nvo
        else:
            nvo.set_siguiente(self.__ini)
            self.__ini = nvo
            
    def insertar_pos(self):
        pos = 0
        while pos < 1:
            pos = Datos().entero('Posicion deonde insertar trabajador')
        if pos != 1:
            if pos <= self.__tamaño():
                nvo = NodoSimple(Trabajador(self.__notarjeta()))
                ant = self.__ini
                while pos > 2:
                    ant = ant.get_siguiente()
                sig = ant.get_siguiente()
                ant.set_siguiente(nvo)
                nvo.set_siguiente(sig)
            else:
                self.insertar_fin()
        else:
            self.insertar_ini()
    
    def insertar_fin(self):
        nvo = Nodo(Datos().cadena('Nuevo nombre'))
        if self.__vacia():
            self.__ini = self.__fin = nvo
        else:
            self.__fin.set_siguiente(nvo)
            self.__fin = nvo
            
    def recorrido(self):
        if not self.__vacia():
            print('Nombres de la lista')
            nvo = self.__ini
            con = 1
            while nvo != None:
                print(f"{con} .- {nvo.get_nombre()}")
                nvo = nvo.get_siguiente()
                con += 1
        else:
            print('Lista vacia...')
            
    def extraer_ini(self):
        if not self.__vacia():
            print(f"Nombre extraido del inicio {self.__ini.get_nombre()}")
            self.__ini = self.__ini.get_siguiente()
        else:
            print('Lista simple vacia...')
            
    def extraer_pos(self):
        if not self.__vacia():
            pos = 0
            while pos < 1 or pos > self.__tamaño():
                pos = Datos().entero('Posicion a extraer')
            if pos > 1 and pos < self.__tamaño():
                ant = self.__ini
                while pos > 2:
                    ant = ant.get_siguiente()
                    pos -= 1
                sig = ant.get_siguiente().get_siguiente()
                print(f"Nombre extraido {ant.get_siguiente().get_siguiente()}")
                ant.set_siguiente(sig)
            elif pos == 1:
                self.__extraer_ini()
            else:
                self.__extraer_fin()
            
    def extraer_fin(self):
        if not self.__vacia():
            print(f"Nombre extraido del final {self.__fin.get_nombre()}")
            ant = self.__fin
            while ant.get_siguiente() != self.__fin:
                ant = ant.get_siguiente()
            self.__fin = ant
            self.__ini.get_siguiente(None)
        else:
            print('Lista vacia')
            
    def buscar(self):
        if not self.__vacia():
            nom = Datos().cadena('Nombre o apellido a buscar').upper()
            nvo = self.__ini
            ban = True
            while nvo != None:
                if nom in nvo.get_nombre():
                    if ban:
                        print('Nombres encontrado:')
                        ban = False
                    print(f"{nvo.get_nombre()}")
                nvo.get_siguiente()
            if ban:
                print('El nombre o apellido no existe...')
        else:
            print('Lista simple vacia...')
            
    def modificar(self):
        if not self.__vacia():
            pos = 0
            while pos < 1 or pos > self.__tamaño():
                pos = Datos().entero('Posicion de la lista a modificar')
            nvo = self.__ini
            while pos > 1:
                nvo = nvo.get_siguiente()
                pos -= 1
            nvo.set_nombre(Datos().cadena('Nuevo nombre'))
        else:
            print('Lista simple vacia')
            
    def borrar(self):
        if not self.__vacia():
            print('lista borrada')
            self.__ini = None
        else:
            print('Lista simple vacia...')