'''
Created on 30 ago. 2024

@author: DELL
'''

def main():
    for pos in range(26):
        dir = 1971+pos*41
        print(f"{chr(pos+65)} - {dir}")

if __name__ == '__main__':
    main()