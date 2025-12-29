'''
Created on 26 oct. 2024

@author: DELL
'''

from ed.base import Datos
from tema3.nodo_doble import NodoDoble
from tema3.producto import Producto

class ProductosA:
    
    def __init__(self):
        self.__ini = None
        self.__fin = None
        
    def __vacia(self):
        return self.__ini == None
    
    def __clave(self):
        clv = 0
        if not self.__vacia():
            act = self.__ini
            while act != None:
                if act.get_dato().clave() > clv:
                    clv = act.get_dato().clave()
                act = act.get_siguiente()
        return clv + 1
    
    def insertar(self):
        nvo = NodoDoble(Producto(self.__clave()))
        if not self.__vacia():
            act = self.__ini
            while act != None and act.get_dato().nombre() < nvo.get_dato().nombre():    
                act = act.get_siguiente()
            if act == self.__ini:
                nvo.set_siguiente(self.__ini)
                self.__ini.set_anterior(nvo)
                self.__ini = nvo
            elif act == None:
                self.__fin.set_siguiente(nvo)
                nvo.set_anterior(self.__fin)
                self.__fin = nvo
            else:
                act.get_anterior().set_siguiente(nvo)
                nvo.set_anterior(act.get_anterior())
                nvo.set_siguiente(act)
                act.set_anterior(nvo)
        else:
            self.__ini = self.__fin = nvo
            
    def extraer(self):
        if not self.__vacia():
            clv = Datos().entero('Clave del producto a extraBer')
            act = self.__ini
            ban = True
            while act != None:
                if clv == act.get_dato().clave():
                    print('Producto extraido')
                    act.get_dato().mostrar()
                    if act == self.__ini:
                        self.__ini = self.__ini.get_siguiente()
                        self.__ini.get_siguiente().set_anterior(None)
                    elif act == self.__fin:
                        self.__fin = self.__fin.get_anterior()
                        self.__fin.get_anterior().set_siguiente(None)
                    else:
                        act.get_siguiente().set_anterior(act.get_anterior())
                        act.get_anterior().set_siguiente(act.get_siguiente())
                    ban = False
                    break
                act = act.get_siguiente()
            if ban:
                print(f"EL producto con clave {clv} no existe")
        else:
            print('Lista de Profuctos vacia...')
            
    def recorrido(self):
        if not self.__vacia():
            act = self.__ini
            while act != None:
                act.get_dato().mostrar()
                act = act.get_siguiente()
        else:
            print('Lista de productos vacia...')      