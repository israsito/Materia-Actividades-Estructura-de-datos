'''
Created on 4 oct. 2024

@author: DELL
'''

from tema3.materia import Materia
from ed.base import Datos, Formato, Menu

class Materias:
    
    def __init__(self, clv):
        self.__obm = Materia()
        obd = Datos()
        self.__obm.set_clave(clv)
        print('Escribe los datos de la materia')
        print(f"Clave: {self.__obm.get_clave()}")
        self.__obm.set_nombre(obd.cadena('Nombre'))
        self.__obm.set_creditos(obd.cadena('Creditos'))
        self.__obm.set_plan(obd.entero('Plan'))
        
    def mostrar(self):
        obf = Formato()
        print(f"| {obf.izq(self.__obm.get_clave(), 5)}", end='')
        print(f"| {obf.izq(self.__obm.get_nombre(), 30)} ", end='')
        print(f"| {obf.izq(self.__obm.get_creditos(), 5)} ", end='')
        print(f"| {obf.izq(self.__obm.get_plan(), 5)} |")
        
    def clave(self):
        return self.__obm.get_clave()
    
    def plan(self):
        return self.__obm.get_plan()
    
    def modificar(self):
        op = 0
        obm = Menu('Modificaciones', ['Nombre', 'Creditos', 'Plan'])
        while op != obm.salir():
            match op := obm.opcion():
                case 1:
                    self.__obm.set_nombre(obm.obd.cadena('Nuevo nombre'))
                case 2:
                    self.__obm.set_creditos(obm.obd.cadena('Nuevos creditos'))
                case 3:
                    self.__obm.set_plan(obm.obd.entero('Nuevo plan'))
                    