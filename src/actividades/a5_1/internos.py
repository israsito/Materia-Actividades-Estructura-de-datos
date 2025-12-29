'''
Created on 23 nov. 2024

@author: DELL
'''
from ed.base import Datos
import random

class Internos:

    def __init__(self):
        can = 0
        while can < 1:
            can = Datos().entero('Cantidad de No.control')
        self.__lista = [0 for _ in range(can)]
        self.__aleatorios()
        self.__mostrar()
        
    def __nocontrol(self):
        año = random.randint(0, 25)
        if año < 10:
            año = '0' + str(año)
        else:
            año = str(año)
        num = str(random.randint(1, 9999))
        n = 4 - len(num)
        num = ('0' * n) + num
        return año + '42' + num 
        
    def __aleatorios(self):
        for pos in range(len(self.__lista)):
            ban = True
            while ban:
                nc = self.__nocontrol()
                ban = False
                for con in range(pos):
                    if self.__lista[con] == nc:
                        ban = True
                        break
            self.__lista[pos] = nc
            
    def __mostrar(self):
        print('Contenido de la lista:')
        for pos in range(len(self.__lista)):
            print(f"{self.__lista[pos]}\t", end='')
            if (pos + 1) % 5 == 0:
                print()
                
    def quicksort(self):
        self.__quicksort(0, len(self.__lista) - 1)
        self.__mostrar()
        
    def __quicksort(self, ini, fin):
        izq = ini 
        der = fin 
        piv = self.__lista[(ini + fin) // 2]
        while izq <= der:
            while self.__lista[izq] < piv:
                izq += 1
            while self.__lista[der] > piv:
                der -= 1
            if izq <= der:
                aux = self.__lista[izq]
                self.__lista[izq] = self.__lista[der]
                self.__lista[der] = aux 
                izq += 1
                der -= 1
        if ini < der:
            self.__quicksort(ini, der)
        if izq < fin:
            self.__quicksort(izq, fin)
            
    def radix(self):
        may = max(self.__lista)
        nd = len(str(may))
        colas = [ [] for _ in range(10)]
        dig = 1
        fac = 1
        while dig <= nd:
            for pos in range(len(self.__lista)):
                colas[int(self.__lista[pos]) // fac % 10].append(self.__lista[pos])
            ind = 0
            for pos in range(9, -1, -1):
                while colas[pos]:
                    self.__lista[ind] = colas[pos].pop(0)
                    ind += 1
            dig += 1
            fac *= 10
        self.__mostrar()
