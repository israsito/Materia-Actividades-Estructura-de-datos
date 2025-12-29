'''
Created on 31 oct. 2024

@author: DELL
'''

def main():
    x = None
    print(True if x else False)
    x = []
    print(True if x else False)
    x = 0
    print(True if x else False)
    x = 0.0
    print(True if x else False)
    x = ''
    print(True if x else False)

if __name__ == '__main__':
    main()