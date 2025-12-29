'''
Created on 4 dic. 2024

@author: DELL
'''

class Hash:
    
    def modulo(self, num, tam):
        return num % tam
    
    def cuadaratica(self, num, tam):
        cua = str(num**2)
        nd = len(str(tam-1))
        if len(cua) > nd:
            di = tam
            while di >= tam and nd > 0:
                ini = len(cua) // 2 - nd // 2                
                fin = len(cua) // 2 - nd // 2 + nd
                di = int(cua[ini:fin])
                if di >= tam:
                    nd -= 1
        else:
            di = int(cua)
        return di
    
    def plegamiento(self, num, tam):
        cad = str(num)
        nd = len(str(tam-1))
        di = tam
        while di >= tam:
            if len(cad) >= nd:
                suma = 0
                ini = 0
                while ini + nd < len(cad):
                    fin = ini + nd
                    suma += int(cad[ini:fin])
                    ini = fin
                suma += int(cad[ini:])
                res = str(suma)
                if len(res) > nd:
                    di = int(res[len(res)-nd:])
                else:
                    di = int(res)
            else:
                di = num
            if di >= tam:
                nd -= 1
        return di
    
    def truncamiento(self, num, tam):
        cad = str(num)
        nd = len(str(tam - 1))
        di = tam
        while di >= tam:
            if len(cad) >= nd:
                pos = 0
                res = ''
                while pos < len(cad):
                    res += cad[pos]
                    pos += 2
                if len(res) > nd:
                    if res[:nd]:
                        di = int(res[:nd])
                    else:
                        di = tam
                else:
                    if res:
                        di = int(res)
                    else:
                        di = tam
            else:
                di = num
            if di >= tam:
                nd -= 1
        return di
    
    '''
    def truncamiento(self, num, tam):
        cad = str(num)
        nd = len(str(tam-1))
        di = tam
        while di >= tam:
            if len(cad) >= nd:
                pos = 0
                res = ''
                while pos < len(cad):
                    res += cad[pos]
                    pos += 2
                if len(res) > nd:
                    di = int(res[:nd])
                else:
                    di = int(res)
            else:
                di = num
            if di >= tam:
                nd -= 1
        return di
    '''