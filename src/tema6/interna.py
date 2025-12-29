'''
Created on 3 dic. 2024

@author: DELL
'''

from ed.base import Datos
import random
from _operator import le


class Interno:
    
    def __init__(self):
        can = 0
        while can < 1:
            can = Datos().entero('Cantidad de datos')
        self.__lista = [0 for _ in range(can)]
        
    def aleatorios(self):
        for pos in range(len(self.__lista)):
            ban = True
            while ban:
                num = random.randint(1, len(self.__lista) * 10)
                ban = False
                for con in range(pos):
                    if self.__lista[con] == num:
                        ban = True
                        break
            self.__lista[pos] = num
        self.__lista.sort()
            
    def mostrar(self):
        print('Contenido de la lista:')
        for pos in range(len(self.__lista)):
            print(f"{self.__lista[pos]}\t", end='')
            if (pos + 1) % 5 == 0:
                print()
                
    def secuencial(self):
        num = 0
        while num < 1:
            num = Datos().entero('Numero a buscar')
        ban = True
        for pos, ele in enumerate(self.__lista):
            if num == ele:
                print(f'Número encontrado en la posición {pos+1}')
                ban = False
                break
        if ban:
            print(f"El número {num}, no esta en el arreglo")
            
    def binaria(self):
        num = 0
        while num < 1:
            num = Datos().entero('Numero a buscar')
        self.__ban = True
        self.__binaria(0, len(self.__lista) - 1, num)
        if self.__ban:
            print(f"El número {num}, no esta en el arreglo")
        
    def __binaria(self, ini, fin, num):
        if ini <= fin:
            pos = (ini + fin) // 2
            if num == self.__lista[pos]:
                print(f"Número encontrado en la posicion {pos+1}")
                self.__ban = False
            else:
                if num < self.__lista[pos]:
                    self.__binaria(ini, pos-1, num)
                else:
                    self.__binaria(pos+1, fin, num)