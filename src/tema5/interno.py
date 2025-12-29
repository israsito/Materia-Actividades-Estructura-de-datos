'''
Created on 15 nov. 2024

@author: DELL
'''

from ed.base import Datos
import random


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
            
    def mostrar(self):
        print('Contenido de la lista:')
        for pos in range(len(self.__lista)):
            print(f"{self.__lista[pos]}\t", end='')
            if (pos + 1) % 5 == 0:
                print()
                
    def burbuja(self):
        for _ in range(len(self.__lista)):
            for pos in range(len(self.__lista) - 1): 
                if self.__lista[pos] > self.__lista[pos + 1]:
                    aux = self.__lista[pos]
                    self.__lista[pos] = self.__lista[pos + 1]
                    self.__lista[pos + 1] = aux
                    
    def burbujam(self):
        for pos in range(len(self.__lista) - 1):
            for x in range(pos + 1, len(self.__lista) - 1):
                if self.__lista[pos] > self.__lista[x]:
                    aux = self.__lista[pos]
                    self.__lista[pos] = self.__lista[x]
                    self.__lista[x] = aux
                    
    def quicksort(self):
        self.__quicksort(0, len(self.__lista) - 1)
        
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
            
    def shellsort(self):
        sal = len(self.__lista) // 2
        while sal > 0:
            con = sal
            while con < len(self.__lista):
                pos = con
                while pos >= sal and self.__lista[pos - sal] > self.__lista[con]:
                    aux = self.__lista[pos - sal]
                    self.__lista[pos- sal] = self.__lista[pos]
                    self.__lista[pos] = aux
                    pos -= sal
                con += 1    
            sal //= 2
            
    def radix(self):
        may = max(self.__lista)
        nd = len(str(may))
        colas = [ [] for _ in range(10)]
        dig = 1
        fac = 1
        while dig <= nd:
            for pos in range(len(self.__lista)):
                colas[self.__lista[pos] // fac % 10].append(self.__lista[pos])
            ind = 0
            for pos in range(10):
                while colas[pos]:
                    self.__lista[ind] = colas[pos].pop(0)
                    ind += 1
            dig += 1
            fac *= 10
            
    def pyhton(self):
        self.__lista.sort()