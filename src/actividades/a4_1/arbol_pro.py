'''
Created on 14 nov. 2024

@author: DELL
'''

from ed.base import Datos
from actividades.a4_1.producto import Producto
from actividades.a4_1.nodo2 import Nodo

class ArbolProducto:
    
    def __init__(self):
        self.__raiz = None
        
    def __clave(self):
        clv = 0
        if self.__raiz:
            self.__lista = []
            self.__ordenar(self.__raiz)
            for pro in self.__lista:
                if pro.clave() > clv:
                    clv = pro.clave()
        return clv + 1
        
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
            
    def __buscar(self, tmp, nom):
        if tmp:
            self.__buscar(tmp.get_izq(), nom)
            if nom in tmp.get_dato().nombre():
                if self.__ban:
                    self.__ban = False
                tmp.get_dato().mostrar()
            self.__buscar(tmp.get_der(), nom)
                
    def __existe(self, nvo):
        act = self.__raiz
        ant = None
        while (act and act.get_dato().nombre() != nvo.get_dato().nombre()):
            ant = act
            if (nvo.get_dato().nombre() < 
                act.get_dato().nombre()):
                act = act.get_izq()
            else:
                act = act.get_der()
        return act, ant
    
    def __balanceo(self, ini, fin):
        if ini <= fin:
            cen = (ini + fin) // 2
            self.nuevo(self.__lista[cen])
            self.__balanceo(ini, cen - 1)
            self.__balanceo(cen + 1, fin)
            
    def nuevo(self, nvo = None):
        if not nvo:
            nvo = Nodo(Producto(self.__clave()))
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
            
    def lista(self):
        if self.__raiz:
            print('lista de productos')
            self.__mostrar(self.__raiz)
        else:
            print('Árbol vacío...')
            
    def buscar(self):
        if self.__raiz:
            nom = Datos().cadena('Nombre del producto a buscar').upper()
            self.__ban = True
            self.__buscar(self.__raiz, nom)
            if self.__ban:
                print(f"El producto {nom}, no esta en el arbol...")
        else:
            print('NO hay cuentas en el arbol...')
                
    def compra(self):
        if self.__raiz:
            nvo = Nodo(Producto(0, 'Nombre del producto a comprar'))
            act, _ = self.__existe(nvo)
            if act:
                can = 0
                while can < 1:
                    can = Datos().entero('unidades de productos a comprar')
                act.get_dato().n_existencia(can)
                pre = 0
                while pre < 1:
                    pre = Datos().real('Precio de compra')
                if pre > act.get_dato().precio():
                    act.get_dato().n_precio(pre + (pre * 0.20))
            else:
                print(f"El producto {nvo.get_dato.nombre()}, no esta en el arbol...")
        else:
            print('Árbol vacío...')
            
    def venta(self):
        if self.__raiz:
            nvo = Nodo(Producto(0, 'Nombre del producto a vender'))
            act, _ = self.__existe(nvo)
            if act:
                if act.get_dato().existencia():
                    can = 0
                    while can < 1 or can > act.get_dato().existencia():
                        can = Datos().entero('Unidades de producto vendidas')
                    act.get_dato().n_existencia(-can)
                    print('Productos vendidos...')
                else:
                    print('el producto no esta en existencia...')
            else:
                print(f"El producto {nvo.get_dato.nombre()}, no esta en el arbol...")
        else:
            print('Árbol de cuentas vacío...')
            
    def eliminar(self):
        if self.__raiz:
            nvo = Nodo(Producto(0, 'Nombre del trabajador a eliminar'))
            act, ant = self.__existe(nvo)
            if act:
                if act.get_izq() and act.get_der():
                    may = act.get_izq()
                    nvo = may
                    while may.get_der():
                        may = may.get_der()
                    may.set_der(act.get_der())
                elif act.get_izq():
                    nvo = act.get_izq()
                elif act.get_der():
                    nvo.get_der()
                else:
                    nvo = None
                if act != self.__raiz:
                    if ant.get_izq() == act:
                        ant.set_izq(nvo)
                    else:
                        ant.set_der(nvo)
                else:
                    self.__raiz = nvo
            else:
                print(f"El Producto {nvo.get_dato().nombre()} no esta en el arbol")
        else:
            print('Árbol vacío...')
            
    def balanceo(self):
        if self.__raiz:
            self.__lista = []
            self.__ordenar(self.__raiz)
            self.__raiz = None
            self.__balanceo(0, len(self.__lista) - 1)
        else:
            print('Arbol vacio')
