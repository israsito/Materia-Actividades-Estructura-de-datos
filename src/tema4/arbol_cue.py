'''
Created on 13 nov. 2024

@author: DELL
'''

from tema4.nodo3 import Nodo
from tema4.cuenta import Cuenta
from ed.base import Datos, Formato

class ArbolCue:
    
    def __init__(self):
        self.__raiz = None
        
    def __nocuenta(self):
        nc = 0
        if self.__raiz:
            self.__lista = []
            self.__ordenar(self.__raiz)
            for cue in self.__lista:
                if cue.nocuenta() > nc:
                    nc = cue.nocuenta()
        return nc + 1
        
    def __ordenar(self, tmp):
        if tmp:
            self.__ordenar(tmp.get_izq())
            self.__lista.append(tmp.get_dato())
            self.__ordenar(tmp.get_der())
            
    def __mostrar(self, tmp):
        if tmp:
            self.__mostrar(tmp.get_izq())
            tmp.get_dato().mostrar()
            self.__mostrar(tmp.get_der())
            
    def __buscar(self, tmp, na):
        if tmp:
            self.__buscar(tmp.get_izq(), na)
            if na in tmp.get_dato().nombre():
                if self.__ban:
                    print('Cuentas encontradas:')
                    tmp.get_dato().titulos()
                    self.__ban = False
                tmp.get_dato().mostrar()
                self.__buscar(tmp.get_der(), na)
                
    def __existe(self, nvo):
        act = self.__raiz
        ant = None
        while act and act.get_dato().nombre() != nvo.get_dato().nombre():
            ant = act
            if nvo.get_dato().nombre < act.get_dato().nombre():
                act = act.get_izq()
            else:
                act = act.get_der()
        return act, ant
    
    def __balanceo(self, ini, fin):
        if ini <= fin:
            cen = (ini + fin) // 2
            self.__insertar(self.__lista[cen])
            self.__balanceo(ini, cen-1)
            self.__balanceo(cen+1, fin)
            
    def insertar(self, nvo = None):
        if not nvo:
            nvo = Nodo(Cuenta(self.__nocuenta()))
        if self.__raiz:
            act, ant = self.__existe(nvo)
            if not act:
                if nvo.get_dato().nombre() < ant.get_dato().nombre():
                    ant.set_izq(nvo)
                else:
                    ant.set_der(nvo)
            else:
                print('Cuenta repetida...') 
        else:
            self.__raiz = nvo
            
    def recorrido(self):
        if self.__raiz:
            print('LIsta de cunetas')
            self.__raiz.get_dato.titulos()
            self.__mostrar(self.__raiz)
            print('Fin del árbol...')
        else:
            print('Árbol vacío...')
            
    def extraer(self):
        if self.__raiz:
            nvo = Nodo(0, 'Nombre del cliente a eliminar...')
            act, ant = self.__existe(nvo)
            if act:
                if act.get_izq() and act.get_der():
                    may = act.get_izq()
                    nvo = may
                    while may.get_der():
                        may = may.get_der()
                    may.set_der(act.get_der())
                    act.get_der.set_pad(may)
                elif act.get_izq():
                    nvo = act.get_izq()
                elif act.get_der():
                    nvo = act.get_der()
                else:
                    nvo = None
                if act != self.__raiz:
                    if ant.get_izq() == act:
                        ant.set_izq(nvo)
                    else:
                        ant.set_der(nvo)
                    if nvo:
                        nvo.set_pad(nvo)
                else:
                    self.__raiz = nvo
                    self.__raiz.set_pad(None)
            else:
                print(f"la Cuenta {nvo} no existe en el arbol...")
        else:
            print('Árbol de cuentas vacio')
    
    def buscar(self):
        if self.__raiz:
            na = Datos().cadena('Nombre o apellido a buscar').upper()
            self.__ban = True
            self.__buscar(self.__raiz, na)
            if self.__ban:
                print(f"El nombre o apeliido {na}, no esta en el arbol...")
            else:
                print('NO hay cuentas en el arbol...')
                
    def deposito(self):
        if self.__raiz:
            nvo = Nodo(Cuenta(0, 'Nombre del cliente a depositar'))
            act, _ = self.__existe(nvo)
            if act:
                mon = 0
                while mon < 1:
                    mon  = Datos().real('Monto a depositar')
                act.get_dato().movimiento(mon)
                print('Deposito realizado con exito')
            else:
                print(f"El cliente {nvo.get_dato.nombre()}, no esta en el arbol...")
        else:
            print('Árbol de cuentas vacío...')
            
    def retiro(self):
        if self.__raiz:
            nvo = Nodo(Cuenta(0, 'Nombre del cliente a hacer un retiro'))
            act, _ = self.__existe(nvo)
            if act:
                if act.get_dato.saldo():
                    mon = 0
                    while mon < 1 or mon > act.get_dato().saldo():
                        mon  = Datos().real('Monto a retirar')
                        if mon > act.get_dato().saldo():
                            print(f"No se puede retirar mos de {Formato().mon(act.get_dato().saldo())}")
                    act.get_dato().movimiento(mon)
                    print('Deposito realizado con exito')
                else:
                    print('La cuenta no tiene saldo')
            else:
                print(f"El cliente {nvo.get_dato.nombre()}, no esta en el arbol...")
        else:
            print('Árbol de cuentas vacío...')
            
    def balanceo(self):
        if self.__raiz:
            self.__lista = None
            self.__ordenar(self.__raiz)
            self.__raiz = None
            self.__balanceo(0, len(self.__lista)-1)
        else:
            print('Arbol vacio')