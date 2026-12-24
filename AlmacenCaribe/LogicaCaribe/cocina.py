#importar modulo y clase
from LogicaCaribe.electrodomestico import Electrodomestico

#cocina es una clase hija de electrodomestico
class Cocinas(Electrodomestico):
    #constructor de la clase hija, se escriben primero los atributos heredados
    def __init__(self, codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso, numquemadores, conexion):
        #instancia al metodo constructor de la clase padre
        super().__init__(codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso)
        self.__numquemadores=numquemadores
        self.__conexion=conexion
        self.__cocinas=[]

        #metodo getter y setter
    def get_numquemadores(self):
        return self.__numquemadores
    
    def set_numquemadores(self, numquemadores):
        self.__numquemadores=numquemadores #se guarda en atributo privado

    def get_conexion(self):
        return self.__conexion
    
    def set_conexion(self, conexion):
        self.__conexion=conexion
    
    def get_cocinas(self):
        return self.__cocinas
        
    def set_cocinas(self,cocinas):
        self.__cocinas=cocinas#se guarda en atributo privado
    

    #comportamientos de la refrigeradora
    #metodo heredado
    def Probar_funcionamiento(self):
        super().Probar_funcionamiento()
        print("Se estan moviendo las perillas")
        print("Si funciona correctamente")
        