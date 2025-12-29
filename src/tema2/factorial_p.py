'''
Created on 9 sep. 2024

@author: DELL
'''

from tema2.factorial import Factorial

def main():
    obf = Factorial()
    obf.mostrar(obf.calcular(obf.numero()))
    
if __name__ == '__main__':
    main()