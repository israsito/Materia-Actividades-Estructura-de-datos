'''
Created on 18 oct. 2024

@author: DELL
'''
from tema3.trabajador import Trabajador
from tema3.nodo_simple import NodoSimple
from ed.base import Datos

class ListaST:
    
    def __init__(self):
        self.__ini = None
        self.__fin = None
        
    def __vacia(self):
        return self.__ini == None
    
    def __notarjeta(self):
        nt = 1
        if not self.__vacia():
            nvo = self.__ini
            while nvo != None:
                if nvo.get_dato().notarjeta() > nt:
                    nt = nvo.get_dato().notarjeta()
                nt += 1
        return nt
    
    def insertar_ini(self):
        nvo = NodoSimple(Trabajador(self.__notarjeta()))
        if not self.__vacia():
            nvo.set_siguiente(self.__ini)
            self.__ini = nvo
        else:
            self.__ini = self.__fin = nvo
        
    def insertar_pos(self):
        pass
    
    def insertar_fin(self):
        nvo = NodoSimple(Trabajador(self.__notarjeta()))
        if not self.__vacia():
            self.__fin.set_siguiente(nvo)
            self.__fin = nvo
        else:
            self.__ini = self.__fin = nvo
    
    def extraer_ini(self):
        if not self.__vacia():
            print('Trabajador eliminado...')
            self.__ini.get_dato().titulos()
            self.__ini.get_dato().mostrar()
            self.__ini = self.__ini.get_siguiente()
        else:
            print('Lista de trabajadores vacia')
    
    def extraer_pos(self):
        if not self.__vacia():
            pos = 0
            while pos < 1 or pos > self.__tamaño():
                pos = Datos().entero('Posicion a extraer')
            if pos != 1:
                if pos != self.__tamaño():
                    ant = self.__ini
                    while pos > 2:
                        ant = ant.get_siguiente()
                        pos -= 1
                    print('Trabajador eliminado')
                    ant.get_dato().titulos()
                    ant.get_siguiente().get_dato().mostrar()
                    ant.set_siguiente(ant.get_siguiente().get_siguiente())
                else:
                    self.extraer_fin()
            else:
                self.extraer_ini()
    
    def extraer_fin(self):
        if not self.__vacia():
            print('Trabajador eliminado...')
            self.__fin.get_dato().titulos()
            self.__fin.get_dato().mostrar()
            ant = self.__fin
            while ant.get_siguiente() != self.__fin:
                ant = ant.get_siguiente()
            self.__fin = ant
            self.__ini.get_siguiente(None)
        else:
            print('Lista de trabajadores vacia')
    
    def recorrido(self):
        if not self.__vacia():
            print('Lista de trabajadores...')
            ban = True
            nvo = self.__ini
            while nvo != None:
                if ban:
                    nvo.get_dato().titulos()
                    ban = False
                nvo.get_dato().mostrar()
                nvo = nvo.get_siguiente()
        else:
            print('Lista de trabajadores vacia...')
    
    def buscar(self):
        if not self.__vacia():
            nom = Datos().cadena('Nombre o apellido a buscar').upper()
            nvo = self.__ini
            ban = True
            while nvo != None:
                if nom in nvo.get_dato().nombre():
                    if ban:
                        nvo.get_dato().titulos()                        
                        ban = False
                    nvo.get_dato().mostrar()
                nvo.get_siguiente()
            if ban:
                print(f"El nombre o apellido {nom} no esta dentro de la lista de traajdores")
        else:
            print('Lista simple vacia...')
    
    def modificar(self):
        if not self.__vacia():
            nt = Datos().entero('No. tarjeta del trabajador a eliminar')
            nvo = self.__ini
            ban = True
            while nvo != None:
                if nt == nvo.get_dato().notarjeta():
                    nvo.get_dato().titulos()                        
                    nvo.get_dato().mostrar()
                    nvo.get_dato().modificar()
                    break
                nvo.get_siguiente()
            if ban:
                print()
        else:
            print(f"El No.tarjeta {nt} no esta dentro de la lista de traajdores")
    
    def borrar(self):
        if not self.__vacia():
            print('lista de trabajdores borrada')
            self.__ini = self.__fin = None
        else:
            print('Lista de trabajadores vacia...')