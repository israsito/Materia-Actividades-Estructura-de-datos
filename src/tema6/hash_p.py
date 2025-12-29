'''
Created on 5 dic. 2024

@author: DELL
'''
from tema6.hash import Hash

def main():
    obh = Hash()
    print(obh.modulo(23420335, 200))
    print(obh.cuadaratica(23420335, 200))
    print(obh.plegamiento(23420335, 200))
    print(obh.truncamiento(23420335, 200))
    
    
if __name__ == '__main__':
    main()