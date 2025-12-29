'''
Created on 25 nov. 2024

@author: DELL
'''
from ed.base import Datos
import random
import pickle

class Externo:
    
    def __init__(self):
        self.__na = 'numeros.ahg'
        self.__aux1 = 'auxiliar1.ahg'
        self.__aux2 = 'auxiliar2.ahg'
        self.__can = 0
        while self.__can < 1:
            self.__can = Datos().entero('Cantidad de numeros')
        self.__limpiar(self.__na)
        for _ in range(self.__can):
            ban = True
            while ban:
                num = random.randint(1, self.__can * 10)
                ban = self.__existe(num)
            self.__guardar(num)
        
    def __limpiar(self, archivo):
        with open(archivo, 'wb') as _ :
            pass
        
    def __existe(self, num):
        try:
            with open(self.__na, 'rb') as oba:
                try:
                    while True:
                        n = pickle.load(oba)
                        if n == num:
                            return True
                except EOFError:
                    return False
        except FileNotFoundError:
            return False
            
    def __guardar(self, num):
        with open(self.__na, 'ab') as oba:
            pickle.dump(num, oba)
            
    def mostrar(self):
        try:
            with open(self.__na, 'rb') as oba:
                try:
                    con = 1
                    while True:
                        num = pickle.load(oba)
                        print(f"{num}\t", end='')
                        if con % 5 == 0:
                            print()
                        con += 1
                except EOFError:
                    pass
        except FileNotFoundError:
            print('NO hay datos...')
            
    def mezla_directa(self):
        part = 1
        while part < self.__can:
            self.__particionmd(part)
            self.__fusionmd(part)
            part *= 2
            
    def __particionmd(self, part):
        self.__limpiar(self.__aux1)
        self.__limpiar(self.__aux2)
        try:
            with (open(self.__na, 'rb') as oba, 
                  open(self.__aux1, 'ab') as ob1, 
                  open(self.__aux2, 'ab') as ob2):
                try:
                    while True:
                        for _ in range(part):
                            num = pickle.load(oba)
                            pickle.dump(num, ob1)
                        for _ in range(part):
                            num = pickle.load(oba)
                            pickle.dump(num, ob2)
                except EOFError:
                    pass
        except FileNotFoundError:
            pass
    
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
    
    def __fusionmd(self, par):
        self.__limpiar(self.__na)
        can = self.__contar(self.__aux1)
        try:
            with (open(self.__na, 'ab') as oba,
                   open(self.__aux1, 'rb') as ob1,
                   open(self.__aux2, 'rb') as ob2):
                try:
                    num1 = pickle.load(ob1)
                    num2 = pickle.load(ob2)
                    while True:
                        con1 = 1
                        con2 = 1
                        while con1 <= par and con2 <= par:
                            if num1 < num2:
                                pickle.dump(num1, oba)
                                can -= 1
                                num1 = pickle.load(ob1)
                                con1 += 1
                            else:
                                pickle.dump(num2, oba)
                                num2 = pickle.load(ob2)
                                con2 += 1
                        if con1 <= par:
                            while con1 <= par:
                                pickle.dump(num1, oba)
                                can -= 1
                                num1 = pickle.load(ob1)
                                con1 += 1
                        else:
                            while con2 <= par:
                                pickle.dump(num2, oba)
                                num2 = pickle.load(ob2)
                                con2 += 1
                except EOFError:
                    if can:
                        try:
                            while True:
                                pickle.dump(num1, oba)
                                num1 = pickle.load(ob1)
                        except EOFError:
                            pass 
                    else:
                        try:
                            while True:
                                pickle.dump(num2, oba)
                                num2 = pickle.load(ob2)
                        except EOFError:
                            pass  
        except FileNotFoundError:
            print('No hay datos en el archivo')
            
    def mezcla_natural(self):
        can = 1
        while can:
            can = self.__particionmn()
            if can:
                self.__fusionmn()
            
    def __particionmn(self):
        self.__limpiar(self.__aux1)
        self.__limpiar(self.__aux2)
        try:
            with (open(self.__na, 'rb') as oba,
                  open(self.__aux1, 'ab') as ob1,
                  open(self.__aux2, 'ab') as ob2):
                try:
                    ban = True
                    num = pickle.load(oba)
                    while True:
                        if ban:
                            pickle.dump(num, ob1)
                        else:
                            pickle.dump(num, ob2)
                        ant = num
                        num = pickle.load(oba)
                        if num <  ant:
                            ban = not ban
                except EOFError:
                    pass
        except FileNotFoundError:
            pass    
        return self.__contar(self.__aux2)                         
        
    def __fusionmn(self):
        self.__limpiar(self.__na)
        can = self.__contar(self.__aux1)
        try:
            with (open(self.__na, 'ab') as oba,
                  open(self.__aux1, 'rb') as ob1,
                  open(self.__aux2, 'rb') as ob2):
                try:
                    num1 = pickle.load(ob1)
                    num2 = pickle.load(ob2)
                    while True:
                        if num1 < num2:
                            pickle.dump(num1, oba)
                            can -= 1
                            num1 = pickle.load(ob1)
                        else:
                            pickle.dump(num2, oba)
                            num2 = pickle.load(ob2)
                except EOFError:
                    if can:
                        try:
                            while True:
                                pickle.dump(num1, oba)
                                num1 = pickle.load(ob1)
                        except EOFError:
                            pass
                    else:
                        try:
                            while True:
                                pickle.dump(num2, oba)
                                num2 = pickle.load(ob2)
                        except EOFError:
                            pass
        except FileNotFoundError:
            pass