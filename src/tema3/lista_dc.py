'''
Created on 29 oct. 2024

@author: DELL
'''

from tema3.nodo_doble import NodoDoble
from tema3.banco import Banco
from ed.base import Datos

class ListaSC:
    
    def __init__(self):
        self.__ini = self.__fin = None
        
    def __vacia(self):
        return self.__ini == None
    
    def __cantidad(self):
        can = 0
        if not self.__vacia():
            act = self.__ini
            while act != self.__fin:
                can += 1
                act = act.get_siguiente()
            can += 1
        return can
    
    def __nocuenta(self):
        nc = 1
        if not self.__vacia():
            nc = self.__fin.get_dato().nocuenta() + 1
        return nc
    
    def insertar(self):
        nvo = NodoDoble(Banco(self.__nocuenta()))
        if not self.__vacia():
            nvo.set_anterior(self.__fin)
            self.__fin.set_siguiente(nvo)
            self.__fin = nvo
        else:
            self.__ini = self.__fin = nvo
        self.__ini.set_anterior(self.__fin)
        self.__fin.set_siguiente(self.__ini)
        
    def extraer(self):
        if not self.__vacia():
            nc = 0
            while nc < 1:
                nc = Datos().entero('No. cuenta a extraer')
            act = self.__ini
            con = 1
            while con <= self.__cantidad():
                if act.get_dato().nocuenta() == nc:
                    print('Cuenta eliminada')
                    act.get_dato().titulos()
                    act.get_dato().mostrar()
                    break
                act = act.get_siguiente()
            if con <= self.__cantidad():
                if con != 1:
                    if con != self.__cantidad():
                        act.get_anterior().set_siguiente(act.get_siguiente())
                        act.get_siguiente().set_anterior(act.get_anterior())
                    else:
                        self.__fin = act.get_anterior()
                        self.__fin.set_siguiente(self.__ini)
                        self.__ini.set_anterior(self.__fin)
                else:
                    self.__ini = act.get_siguiente()
                    self.__ini.set_anterior(self.__fin)
                    self.__fin.set_siguiente(self.__ini)
            else:
                print(f"La cuenta {nc} no existe")
        else:
            print('Lista de ceuntas vacía...')
            
    def recorrido(self):
        if not self.__vacia():
            print('Lista de cuentas...')
            act = self.__ini
            con = 1
            while con <= self.__cantidad():
                if con == 1:
                    act.get_dato().titulos()
                act.get_dato().mostrar()
                con += 1
                act = act.get_siguiente()
        else:
            print('Lista de cuentas vacia...')
    
    def buscar(self):
        if not self.__vacia():
            na = Datos().cadena('Nombre o apellido a buscar').upper()
            act = self.__ini
            con = 1
            ban = True
            while con <= self.__cantidad():
                if na in act.get_dato().nombre():
                    if ban:
                        act.get_dato().titulos()
                        ban = False
                    act.get_dato().mostrar()
                con += 1
                act = act.get_siguiente()
            if ban:
                print(f"El nombre o apellido {na} no esta en la lista...")
        else:
            print('Lista de cuentas vacia...')
            
    def modificar(self):
        if not self.__vacia():
            nc = 0
            while nc < 1:
                nc = Datos().entero('No. cuenta a modificar')
            act = self.__ini
            con = 1
            while con <= self.__cantidad():
                ant = act
                if nc == act.get_dato().nocuenta():
                    print('Datos actuales de la cuenta')
                    act.get_dato().titulos()
                    act.get_dato().mostrar()
                    act.get_dato().set_nombre(Datos().entero('Nuevo nombre?'))
                    break
                con += 1
                act = act.get_siguiente()
            if con <= self.__cantidad():
                if con != 1:
                    ant.set_siguiente(act.get_siguiente())
                else:
                    ant.set_siguiente(act.get_siguiente())
                    self.__fin = ant
            else:
                self.__ini = act.get_siguiente()
                self.__fin.set_siguiente(self.__fin)
                
        else:
            print('Lista de cuentas vacia...')
            
    def borrar(self):
        if not self.__vacia():
            self.__ini = self.__fin = None
            print('Lista de cuentas borrada...')
        else:
            print('Lista de cuentas vacia...')