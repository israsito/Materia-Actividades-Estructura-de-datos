'''
Created on 5 sep. 2024

@author: DELL
'''
from tema2.elevar import Elevar

def main():
    obe = Elevar()
    obe.mostrar(obe.elevar(obe.numero(), obe.potencia()))


if __name__ == '__main__':
    main()