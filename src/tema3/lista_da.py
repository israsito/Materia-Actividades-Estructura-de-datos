'''
Created on 23 oct. 2024

@author: DELL
'''
from tema3.nodo_doble import NodoDoble
from tema1.alumno import Alumno
from ed.base import Datos

class ListaDA:
    
    def __init__(self):
        self.__ini = None
        self.__fin = None
        
    def __no_vacia(self):
        return self.__ini != None
    
    def __cantidad(self):
        can = 0
        if self.__no_vacia():
            act = self.__ini
            while act != None:
                can += 1
                act = act.get_siguiente()
            return can
        
    def insertar_ini(self):
        print('Alumno a inserar por el inicio')
        nvo = NodoDoble(Alumno())
        if self.__no_vacia():
            self.__ini.set_anterior(nvo)
            nvo.set_siguiente(self.__ini)
            self.__ini = nvo
        else:
            self.__ini = self.__fin = nvo
    
    def insertar_pos(self):
        if self.__no_vacia():
            pos = 0
            while pos < 1 or pos > self.__cantidad():
                pos = Datos().entero('Posicion donde se insertara el alumno...')
            if pos != 1:
                if pos <= self.__cantidad():
                    nvo = NodoDoble(Alumno())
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
        print('Alumno a insertar por el final:')
        nvo = NodoDoble(Alumno())
        if self.__no_vacia():
            self.__fin.set_siguiente(nvo)
            nvo.set_anterior(self.__fin)
            self.__fin = nvo
        else:
            self.__ini = self.__fin = nvo
    
    def extraer_ini(self):
        if self.__no_vacia():
            self.__ini.get_dato().mostrar()
            if self.__ini != self.__fin:
                self.__ini = self.__ini.get_siguiente()
                self.__ini.set_anterior(None)
            else:
                self.__ini = self.__fin =  None
        else:
            print('Lista de Alumnos vacia...')
    
    def extraer_pos(self):
        if self.__no_vacia():
            pos = 0
            while pos < 1 or pos > self.__cantidad():
                pos = Datos().entero('Posicion del alumno a extraer')
            if pos != 1:
                if pos != self.__cantidad():
                    act = self.__ini
                    while pos > 1:
                        act = act.get_siguiente()
                        pos -= 1
                    act.get_dato().mostrar()
                    act.get_anterior().set_siguiente(act.get_siguiente())
                    act.get_siguiente().set_anterior(act.get_anterior())
                else:
                    self.extraer_ini()
            else:
                self.extraer_fin()
        else:
            print('Lista de alumnos vacia')
    
    def extraer_fin(self):
        if self.__no_vacia():
            print('Alumno eliminado...')
            self.__fin.get_dato().mostrar()
            if self.__ini != self.__fin:
                self.__fin = self.__fin.get_anterior()
                self.__fin.set_siguiente(None)
            else:
                self.__ini = self.__fin =  None
        else:
            print('Lista de Alumnos vacia...')
    
    def recorrido(self):
        if self.__no_vacia():
            print('Contenido de la lista:')
            nvo = self.__ini
            while nvo != None:
                nvo.get_dato().mostrar()
                nvo = nvo.get_siguiente()
        else:
            print('Lista de Alumnos vacia...')
    
    def buscar(self):
        if self.__no_vacia():
            alu = Datos().cadena('Nombre del Alumno a buscar').upper()
            nvo = self.__ini
            ban = True
            while nvo != None:
                if alu in nvo.get_dato().nombre():
                    if ban:
                        print('Alumnos encontrados encontrados')
                        ban = False
                    nvo.get_dato().mostrar()
                nvo = nvo.get_siguiente()
            if ban:
                print(f"El alumno {alu}, no existe...")
        else:
            print('Lista de alumnos vacia')
    
    def modificar(self):
        if self.__no_vacia():
            nc = Datos().cadena('No. control del Alumno a buscar').upper()
            nvo = self.__ini
            while nvo != None:
                if nc == nvo.get_dato().nocontrol():
                    print('ALumno encontrado...')
                    nvo.get_dato().mostrar()
                    nvo.get_dato().modificar()
                nvo = nvo.get_siguiente()
        else:
            print('Lista de alumnos vacia')
        
    def borrar(self):
        if self.__no_vacia():
            self.__ini = self.__fin = None
            print('Lista de alumnos borrada...')
        else:
            print('Lista de alumnos vacía...')