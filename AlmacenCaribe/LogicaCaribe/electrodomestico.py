#importar el modulo ABC para clases abstractas
from abc import ABC, abstractmethod
#ya se puede trabajar con clases abstractas.


#la clase padre es una clase abstracta
class Electrodomestico(ABC):
    #constructor de la clase abstracta Electrodomestico
    def __init__(self, codigo, categoria, marca, modelo,existencias,proveedor, precio,garantia, fechaingreso):
        self.__codigo=codigo
        self.__categoria=categoria
        self.__marca=marca
        self.__modelo=modelo
        self.__existencias=existencias
        self.__proveedor=proveedor
        self.__precio=precio
        self.__garantia=garantia
        self.__fechaingreso=fechaingreso

    #uso de getter y setter
    #el encapsulamiento permite el control de acceso a los atributos 

    def get_codigo(self):     #obtiene el atributo privado
        return self.__codigo
    
    def set_codigo(self, codigo): #nuevo atributo privado
        self.__codigo=codigo #se guarda en atributo privado

    def get_categoria(self):
        return self.__categoria
    
    def set_categoria(self, categoria):
        self.__categoria=categoria

    def get_marca(self):
        return self.__marca
    
    def set_marca(self, marca):
        self.__marca=marca
    
    def get_modelo(self):
        return self.__modelo
    
    def set_modelo(self,modelo):
        self.__modelo=modelo

    def get_existencias(self):
        return self.__existencias
    
    def set_existencias(self, existencias):
        self.__existencias=existencias

    def get_proveedor(self):
        return self.__proveedor
    
    def set_proveedor(self, proveedor):
        self.__proveedor=proveedor

    def get_precio(self):
        return self.__precio
    
    def set_precio(self, precio):
        self.__precio=precio

    def get_garantia(self):
        return self.__garantia
    
    def set_garantia(self, garantia):
        self.__garantia=garantia

    def get_fechaingreso(self):
        return self.__fechaingreso
    
    def set_fechaingreso(self, fechaingreso):
        self.__fechaingreso=fechaingreso

    #decorador 
    @abstractmethod
    #metodo generico
    def Probar_funcionamiento(self):
        pass #vacio cada uno implementa a su manera
    

    
