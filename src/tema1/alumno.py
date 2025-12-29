'''
Created on 27 ago. 2024

@author: DELL
'''

from ed.base import Datos, Formato, Menu

class Alumno:
    
    def __init__(self):
        obd = Datos()
        print('Escribe los datos del alumno\n')
        self.nc = obd.cadena('NO. control del alumno').upper()
        self.nom = obd.cadena('Nombre').upper()
        self.edad = obd.entero('Edad')
        self.sexo = obd.caracter('Sexo').upper()
        
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.izq(self.nc, 10)} | {obf.izq(self.nom, 30)} | {obf.izq(self.edad, 4)} | {obf.izq(self.sexo, 3)} |")
        
    def modificar(self):
        op = 0
        obm = Menu('Modificaciones', ['nombre', 'edad', 'sexo'])
        while op != obm.salir():
            match op := obm.opcion():
                case 1:
                    self.nom = obm.obd.cadena('Nuevo nombre').upper()
                case 2:
                    self.edad = obm.obd.entero('Nuevo edad')
                case 3:
                    self.sexo = obm.obd.caracter('Nuevo sexo').upper()
                    
    def ncontrol(self):
        return self.nc
    
    def nombre(self):
        return self.nom