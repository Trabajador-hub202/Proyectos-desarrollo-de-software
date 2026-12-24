#importar modulo y clase
from LogicaCaribe.electrodomestico import Electrodomestico

#cocina es una clase hija de electrodomestico
class Licuadoras(Electrodomestico):
    #constructor de la clase hija, se escriben primero los atributos heredados
    def __init__(self, codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso, velocidad,color):
        #instancia al metodo constructor de la clase padre
        super().__init__(codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso)
        self.__velocidad=velocidad
        self.__color=color
        self.__licuadoras=[]
       
        #metodo getter y setter
    def get_velocidad(self):
        return self.__velocidad
    
    def set_velocidad(self, velocidad):
        self.__velocidad=velocidad #se guarda en atributo privado

    def get_color(self):
        return self.__color
    
    def set_color(self, color):
        self.__color=color #se guarda en atributo privado

    def get_licuadoras(self):
        return self.__licuadoras
        
    def set_licuadoras(self,licuadoras):
        self.__licuadoras=licuadoras#se guarda en atributo privado

    #comportamientos de la refrigeradora
    #metodo heredado
    def Probar_funcionamiento(self):
        super().Probar_funcionamiento()
        print("Se estan moviendo las aspas")
        print("Si funciona correctamente")
        