'''
Created on 30 ago. 2024

@author: DELL
'''

import sys

def main():
    print(f"un entero ocupa {sys.getsizeof(0)} bytes")
    print(f"un flotante ocupa {sys.getsizeof(0.0)} bytes")
    print(f"una cadena ocupa {sys.getsizeof('')} bytes")
    print(f"un booleano ocupa {sys.getsizeof(True)} bytes")

if __name__ == '__main__':
    main()