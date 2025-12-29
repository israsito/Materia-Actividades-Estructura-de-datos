'''
Created on 10 sep. 2024

@author: DELL
'''
from ed.base import Datos


class Pila:
    
    def __init__(self):
        tam = 0
        while tam < 1:
            tam = Datos().entero('Cual es el tamaño de la pila')
        self.pila = [0 for _ in range(tam)]
        self.pos = -1
        
    def __vacia(self):
        return self.pos == -1
    
    def __llena(self):
        return self.pos == len(self.pila) - 1
    
    def insertar(self):
        if not self.__llena():
            cal = -1
            while cal < 0 or cal > 100:
                cal = Datos().entero('Cual es la calificación')
            if cal < 70:
                cal = 'NA'
            self.pos += 1
            self.pila[self.pos] = cal
        else:
            print('Pila llena...')
            
    def extraer(self):
        if not self.__vacia():
            print(f"Calificacione extraida {self.pila[self.pos]}")
            self.pos -= 1
        else:
            print('Pila vacia...')
            
    def recorrido(self):
        if not self.__vacia():
            aux = [0 for _ in range(len(self.pila))]
            print('Contenido de la pila...')
            tam = self.pos + 1
            for x in range(tam):
                cal = self.pila[self.pos]
                self.pos -= 1
                aux[x] = cal
                print(cal)
            for x in range(tam-1, -1, -1):
                self.pos+=1
                self.pila[self.pos] = aux[x]
        else:
            print('Pila vacía...')
            
    def buscar(self):
        if not self.__vacia():
            aux = [0 for _ in range(len(self.pila))]
            calb = -1
            while calb < 0 or calb > 100:
                calb = Datos().entero('Calificaion a buscar...')
            if calb < 70:
                calb = 'NA'
            ban = True
            tam = self.pos + 1
            for x in range(tam):
                cal = self.pila[self.pos]
                self.pos -= 1
                aux[x] = cal
                if calb == cal:
                    if ban:
                        print('Posiciones deonde esta la calificacion:')
                    print(self.pos+2)
                    ban = False
            for x in range(tam-1, -1, -1):
                self.pos+=1
                self.pila[self.pos] = aux[x]
        else:
            print('Pila vacía...')
            
    def borrar(self):
        if not self.__vacia():
            print('Contenido eliminado:')
            for x in range(self.pos, -1, -1):
                cal = self.pila[x]
                print(cal)
            self.pos =-1
            print('Pila borrada...')
        else:
            print('Pila vacia...')