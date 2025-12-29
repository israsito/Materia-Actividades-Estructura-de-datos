'''
Created on 11 dic. 2024

@author: DELL
'''

from tema6.hash import Hash
from ed.base import Datos
import random

class NumHash:
    
    def __init__(self):
        can = 0
        while can < 10:
            can = Datos().entero('Cantidad de Datos')
        self.__lista = [0 for _ in range(can)]
        self.__hash = 0
        print('Funcion hash a utilizar \n1 --> Modulo \n2 --> Cuadratica \n3 --> PLegamiento \n4 --> Truncamiento')
        while self.__hash < 1 or self.__hash > 4:
            self.__hash = Datos().entero('Elige una opcion 1-4')
        self.__aleatorios()
        self.__mostrar()
    
    def __aleatorios(self):
        for _ in range(len(self.__lista)):
            ban = True
            while ban:
                num = random.randint(1, len(self.__lista) * 10)
                ban = self.__existe(num)
                if not ban:
                    di = self.__direccion(num)
                    while self.__lista[di] != 0:
                        di = 0 if di == len(self.__lista) - 1 else di + 1
                    self.__lista[di] = num
                    
    def __direccion(self, num):
        obh = Hash()
        match self.__hash:
            case 1:
                di = obh.modulo(num, len(self.__lista))
            case 2:
                di = obh.cuadaratica(num, len(self.__lista))
            case 3:
                di = obh.plegamiento(num, len(self.__lista))
            case 4:
                di = obh.truncamiento(num, len(self.__lista))
        return di
    
    def __existe(self, num):
        ban = False
        for pos in range(len(self.__lista)-1):
            if self.__lista[pos] == num:
                ban = True
                break
        return ban
    
    def __mostrar(self):
        print('Contenido de la lista:')
        for pos in range(len(self.__lista)):
            print(f"{self.__lista[pos]}\t", end='')
            if (pos + 1) % 5 == 0:
                print()
        print()
                
    def buscar(self, num):
        ban = True
        di = self.__direccion(num)
        pos = di
        while self.__lista[di] != num:
            di = 0 if di == len(self.__lista) - 1 else di + 1
            if di == pos:
                print('El numero no esta en la lista')
                ban = False
                break
        if ban:
            print(f"Encontrado en la posicion {di + 1}")