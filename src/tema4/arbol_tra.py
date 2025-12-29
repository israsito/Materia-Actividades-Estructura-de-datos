'''
Created on 11 nov. 2024

@author: DELL
'''

from tema3.trabajador import Trabajador
from tema4.nodo2 import Nodo

class Arbol:
    
    def __init__(self):
        self.__raiz = None
        
    def __existe(self, nvo):
        ant = None
        act = self.__raiz
        while act and act.get_dato().nombre() != nvo.get_dato().nombre():
            ant = act
            if nvo.get_dato().nombre() < act.get_dato().nombre():
                act = act.get_izq()
            else:
                act = act.get_der()
        return act, ant
    
    def __notarjeta(self):
        nt = 0
        if self.__raiz:
            self.__lista = []
            self.__ordenar(self.__raiz)
            for tra in self.__lista:
                if tra.notarjeta() > nt:
                    nt = tra.notarjeta()
        return nt + 1
            
    def __ordenar(self, tmp):
        if tmp:
            self.__ordenar(tmp.get_izq())
            self.__lista.append(tmp.get_dato())
            self.__ordenar(tmp.get_der())
            
    def __balanceo(self, ini, fin):
        if ini <= fin:
            cen = (ini + fin) // 2
            self.__insertar(self.__lista[cen])
            self.__balanceo(ini, cen - 1)
            self.__balanceo(cen + 1, fin)
        
            
    def __insertar(self, num):
        nvo = Nodo(num)
        if self.__raiz:
            act, ant = self.__existe(nvo)
            if not act:
                if nvo.get_dato() < ant.get_dato():
                    ant.set_izq(nvo)
                else:
                    ant.set_der(nvo)
        else:
            self.__raiz = nvo
               
    def insertar(self):
        nvo = Nodo(Trabajador(self.__notarjeta()))
        if self.__raiz:
            act, ant = self.__existe(nvo)
            if not act:
                if nvo.get_dato().nombre() < ant.get_dato().nombre():
                    ant.set_izq(nvo)
                else:
                    ant.set_der(nvo)
                print('Trabajador agragado al arbol...')
            else:
                print('Trabjador repetido...')
        else:
            self.__raiz = nvo
            print('Trabajdor agregado al arbol')
            
    def fusion(self):
        if self.__raiz:
            nvo = Nodo(Trabajador(0, 'Nombre del trabajdor'))
            act, ant = self.__existe(nvo)
            if act:
                if act.get_izq() and act.get_der():
                    may = act.get_izq()
                    nvo = may
                    while may.get_der():
                        may = may.get_der()
                    may.set_der(act.get_der)
                elif act.get_izq():
                    nvo = act.get_izq()
                elif act.get_der():
                    nvo.get_der()
                else:
                    nvo = None
                if act != self.__raiz:
                    if ant.get_izq() == act:
                        ant.setz_izq(nvo)
                    else:
                        ant.set_der(nvo)
                else:
                    self.__raiz = nvo
            else:
                print(f"El trabajador {nvo.get_dato().nombre()} no esta en el arbol")
        else:
            print('Árbol vacío...')
            
    def copiado(self):
        if self.__raiz:
            nvo = Nodo(Trabajador(0, 'Nombre del trabajdor...'))
            act, ant = self.__existe(nvo)
            if act:
                if act.get_izq() and act.get_der():
                    suc = act.get_izq()
                    asuc = act
                    while suc.get_der():
                        asuc = suc
                        suc = suc.get_der()
                    act.set_dato(suc.get_dato())
                    if asuc != act:
                        asuc.get_der(suc.get_izq())
                    else:
                        asuc.set_izq(suc.get_izq())
                elif self.__izq():
                    suc = act.get_izq()
                    asuc = act
                    while suc.get_der():
                        asuc = suc
                        suc = suc.get_der()
                    act.set_dato(suc.get_dato())
                    if asuc != act:
                        asuc.get_der(suc.get_izq())
                    else:
                        asuc.set_izq(suc.get_izq())
                elif act.get_der():
                    suc = act.get_der()
                    asuc = act
                    while suc.get_izq():
                        asuc = suc
                        suc = suc.get_izq()
                    act.set_dato(suc.get_dato())
                    if asuc != act:
                        asuc.get_izq(suc.get_der())
                    else:
                        asuc.set_der(suc.get_der())
                else:
                    if act != self.__raiz:
                        if ant.set_izq() == act:
                            ant.set_izq(None)
                        else:
                            ant.set_der(None)
                    else:
                        self.__raiz = None
            else:
                print(f"El número {nvo.get_dato()}")
        else:
            print('Árbol vacío...')
            
    def amplitud(self):
        if self.__raiz:
            tmp = self.__raiz
            cola = []
            cola.append(tmp)
            print('Contenido del árbol:')
            while cola:
                tmp = cola.pop(0)
                print(f"{tmp.get_dato().mostrar()}")
                if tmp.get_izq():
                    cola.append(tmp.get_izq())
                if tmp.get_der():
                    cola.append(tmp.get_der())
            print('Fin del árbol...')
        else:
            print('Árbol vacío...')
            
    def profundidad(self):
        if self.__raiz:
            tmp = self.__raiz
            pila = []
            pila.append(tmp)
            print('Contenido del árbol:')
            while pila:
                tmp = pila.pop()
                print(f"{tmp.get_dato().mostrar()}")
                if tmp.get_der():
                    pila.append(tmp.get_der())
                if tmp.get_izq():
                    pila.append(tmp.get_izq())
            print('Fin del árbol...')
        else:
            print('Árbol vacío...')
            
    def buscar(self):
        if self.__raiz:
            nvo = Nodo(Trabajador(0, 'Nombre del trabajador'))
            act, _ = self.__existe(nvo)
            if act:
                print('El número si está en el árbol...')
            else:
                print('El número no está en el árbol...')
        else:
            print('Árbol vacío...')
            
    def balanceo(self):
        if self.__raiz:
            self.__lista = []
            self.__ordenar(self.__raiz)
            self.__raiz = None
            self.__balanceo(0, len(self.__lista) - 1)
        else:
            print('Árbol vacio...')