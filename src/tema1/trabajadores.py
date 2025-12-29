'''
Created on 28 ago. 2024

@author: DELL
'''
from tema1.trabajador import Trabajador
from ed.base import Datos

class Trabajadores:
    
    def __init__(self):
        self.lt = []
        
    def nuevo(self):
        obt = Trabajador()
        self.lt.append(obt)
        
    def lista(self):
        if self.lt:
            print('Lista de trabajadores...')
            for obt in self.lt:
                obt.mostrar()
        else:
            print('No hay tabajadores...')
            
    def buscar(self):
        if self.lt:
            na = Datos().cadena('Nombre o apellido a buscar').upper()
            ban = True
            for obt in self.lt:
                if na in obt.nombre():
                    if ban:
                        print('Trabajadores encontrados...')
                    obt.mostrar()
                    ban = False
            if ban:
                print(f"No ha trabajadores con {na}...")
        else:
            print('No hay trabajadores...')
                    
    def modificar(self):
        if self.lt:
            nt = 0
            while nt < 1:
                nt = Datos().entero('No. tarjeta del trabajador a buscar')
            ban = True
            for obt in self.lt:
                if nt == obt.ntarjeta():
                    print('Trabajador encontrado...')
                    obt.mostrar()
                    obt.modificar()
                    ban = False
                    break
            if ban:
                print(f"No hay trabajadores con {nt}...")
        else:
            print('No hay trabajadores...')
            
    def eliminar(self):
        if self.lt:
            nt = 0
            while nt < 1:
                nt = Datos().entero('No. tarjeta del trabajador a eliminar')
            ban = True
            for pos, obt in enumerate(self.lt):
                if nt == obt.ntarjeta():
                    print('Trabajador encontrado...')
                    obt.mostrar()
                    sn = 0
                    while sn < 1 or sn > 2:
                        sn = Datos().entero('Lo eliminamos? [1]-Si    [2]-No')
                    if sn == 1:
                        del self.lt[pos]
                        print('Trabajador eliminado...')
                    else:
                        print('No se elimino...')
                    ban = False
                    break
            if ban:
                print(f"No hay trabajadores con {nt}...")
        else:
            print('No hay trabajadores...')