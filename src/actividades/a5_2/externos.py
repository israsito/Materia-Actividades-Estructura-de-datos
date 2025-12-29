'''
Created on 3 dic. 2024

@author: DELL
'''
from ed.base import Datos
import random
import pickle


class Externo:
    
    def __init__(self):
        self.__arc = 'noctrl.iam'
        self.__aux1 = 'aux1.iam'
        self.__aux2 = 'aux2.iam'
        self.__can = 0
        while self.__can < 1:
            self.__can = Datos().entero('Cantidad de no control')
        self.__limpiar(self.__arc)
        for _ in range(self.__can):
            ban = True
            while ban:
                nc = self.__nocontrol()
                ban = self.__existe(nc)
            self.__guardar(nc)
        self.__mostrar()
        print()
        
    def __limpiar(self, arc):
        with open(arc, 'wb') as _:
            pass
        
    def __guardar(self, num):
        with open(self.__arc, 'ab') as arc:
            pickle.dump(num, arc)
        
    def __existe(self, nc):
        try:
            with open(self.__arc, 'rb') as arc:
                try:
                    while True:
                        n = pickle.load(arc)
                        if n == nc:
                            return True
                except EOFError:
                    return False
        except FileNotFoundError:
            return False
        
    def __nocontrol(self):
        año = random.randint(0, 30)
        if año < 10:
            año = '0' + str(año)
        else:
            año = str(año)
        num = str(random.randint(1, 999))
        n = 4 - len(num)
        num = ('0' * n) + num
        return año + '42' + num 
    
    def __contar(self, archivo):
        con = 0
        try:
            with open(archivo, 'rb') as oba:
                try:
                    while True:
                        pickle.load(oba)
                        con += 1
                except EOFError:
                    return con
        except FileNotFoundError:
            return con
            
    def __mostrar(self):
        try:
            with open(self.__arc, 'rb') as arc:
                try:
                    con = 1
                    while True:
                        num = pickle.load(arc)
                        print(f"{num}\t", end='')
                        if con % 5 == 0:
                            print()
                        con += 1
                except EOFError:
                    pass
        except FileNotFoundError:
            print('NO hay datos...')
            
    def __particion(self):
        self.__limpiar(self.__aux1)
        self.__limpiar(self.__aux2)
        try:
            with (open(self.__arc, 'rb') as arc,
                  open(self.__aux1, 'ab') as ob1,
                  open(self.__aux2, 'ab') as ob2):
                try:
                    ban = True
                    num = pickle.load(arc)
                    while True:
                        if ban:
                            pickle.dump(num, ob1)
                        else:
                            pickle.dump(num, ob2)
                        ant = num
                        num = pickle.load(arc)
                        if num > ant:
                            ban = not ban
                except EOFError:
                    pass
        except FileNotFoundError:
            pass    
        return self.__contar(self.__aux2)                         
        
    def __fusion(self):
        self.__limpiar(self.__arc)
        can = self.__contar(self.__aux1)
        try:
            with (open(self.__arc, 'ab') as arc,
                  open(self.__aux1, 'rb') as ob1,
                  open(self.__aux2, 'rb') as ob2):
                try:
                    num1 = pickle.load(ob1)
                    num2 = pickle.load(ob2)
                    while True:
                        if num1 > num2:
                            pickle.dump(num1, arc)
                            can -= 1
                            num1 = pickle.load(ob1)
                        else:
                            pickle.dump(num2, arc)
                            num2 = pickle.load(ob2)
                except EOFError:
                    if can:
                        try:
                            while True:
                                pickle.dump(num1, arc)
                                num1 = pickle.load(ob1)
                        except EOFError:
                            pass
                    else:
                        try:
                            while True:
                                pickle.dump(num2, arc)
                                num2 = pickle.load(ob2)
                        except EOFError:
                            pass
        except FileNotFoundError:
            pass
        
    def mezcla_nat(self):
        can = 1
        while can:
            can = self.__particion()
            if can:
                self.__fusion()
        self.__mostrar()
