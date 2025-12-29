'''
Created on 2 oct. 2024

@author: DELL
'''

from ed.base import Datos
from tkinter.constants import FALSE

class ColaCircular:
    
    def __init__(self):
        tam = 0
        while tam < 1:
            tam = Datos().entero('Cual es el tamaño de la cola')
        self.__cola = [0 for _ in range(tam)]
        self.__ini = -1
        self.__fin = -1
        
    def __vacia(self):
        return self.__ini == -1
    
    def __llena(self):
        return self.__ini -1 == self.__fin or self.__ini == 0 and self.__fin == len(self.__cola) - 1
    
    def insertar(self):
        if not self.__llena():
            num = Datos().entero('Número a insertar')
            if self.__vacia():
                self.__ini = 0
                self.__fin = 0
            elif self.__fin == len(self.__cola) - 1:
                self.__fin = 0
            else:
                self.__fin += 1
            self.__cola[self.__fin] = num
        else:
            print('Cola circular llena...')
            
    def extraer(self):
        if not self.__vacia():
            print(f"Número extraido {self.__cola[self.__ini]}")
            if self.__ini == self.__fin:
                self.__ini = -1
                self.__fin = -1
            elif self.__ini == len(self.__cola)-1:
                self.__ini = 0
            else:
                self.__ini += 1
        else:
            print('Cola circular llena...')
            
    def recorrido(self):
        if not self.__vacia():
            print('Contenido de la cola circular...')
            pos = self.__ini
            while pos % len(self.__cola) != self.__fin:
                print(f"{pos%len(self.__cola) + 1} .- {self.__cola[pos%len(self.__cola)]}")
                pos += 1
            print(f"{pos%len(self.__cola) + 1} .- {self.__cola[pos%len(self.__cola)]}")
        else:
            print('Cola circular vacia...')
            
    def buscar(self):
        if not self.__vacia():
            num = Datos().entero('NUmero a buscar')
            ban = True
            pos = self.__ini
            if self.__ini <= self.__fin:
                while pos <= self.__ini:
                    pos, ban = self.__compara(num, pos, ban)
            else:
                while pos < len(self.__cola):
                    pos, ban = self.__compara(num, pos, ban)
                pos = 0
                while pos <= self.__fin:
                    pos, ban = self.__compara(num, pos, ban)
            if ban:
                print(f"El numero {num} no está en la cola....")
        else:
            print('Cola circular vacia...')
                
    
    def __compara(self, num, pos, ban):
        if self.__cola[pos] == num:
            if ban:
                print('Posiciones donde se encontro el numero')
                ban = FALSE
            print(pos + 1)
            pos += 1
        return pos, ban
    
    def borrar(self):
        self.__ini = self.__fin = -1
        print('Cola borrada...')