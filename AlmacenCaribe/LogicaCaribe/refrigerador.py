#importar modulo y clase
from LogicaCaribe.electrodomestico import Electrodomestico

#refrigerador es una clase hija de electrodomestico
class Refrigeradoras(Electrodomestico):
    #constructor de la clase hija, se escriben primero los atributos heredados
    def __init__(self, codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso, numpuertas,niveltemp):
        #instancia al metodo constructor de la clase padre
        super().__init__(codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso)
        self.__numpuertas=numpuertas
        self.__niveltemp=niveltemp
        self.__refrigeradoras=[]

        #metodo getter y setter
    def get_numpuertas(self):
        return self.__numpuertas
    
    def set_numpuertas(self, numpuertas):
        self.__numpuertas=numpuertas #se guarda en atributo privado

    def get_niveltemp(self):
        return self.__niveltemp
    
    def set_niveltemp(self, niveltemp):
        self.__niveltemp=niveltemp

    def get_refrigeradoras(self):
        return self.__refrigeradoras
        
    def set_refrigeradoras(self,refrigeradoras):
        self.__refrigeradoras=refrigeradoras#se guarda en atributo privado

    #comportamientos de la refrigeradora
    #metodo heredado
    def Probar_funcionamiento(self):
        super().Probar_funcionamiento()
        print("Se esta acercando el termostato para saber si esta enfriando")
        print("Si funciona correctamente")
