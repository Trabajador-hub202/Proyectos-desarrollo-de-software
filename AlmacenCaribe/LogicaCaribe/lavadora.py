#importar modulo y clase
from LogicaCaribe.electrodomestico import Electrodomestico

#lavadora es una clase hija de electrodomestico
class Lavadoras(Electrodomestico):
    #constructor de la clase hija, se escriben primero los atributos heredados
    def __init__(self, codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso, modolavado,color):
        #instancia al metodo constructor de la clase padre
        super().__init__(codigo, categoria, marca, modelo, existencias,proveedor, precio,garantia, fechaingreso)
        self.__modolavado=modolavado
        self.__color=color
        self.__lavadoras=[]
      

        #metodo getter y setter
    def get_modolavado(self):
        return self.__modolavado
    
    def set_modolavado(self, modolavado):
        self.__modolavado=modolavado #se guarda en atributo privado

    def get_color(self):
        return self.__color
    
    def set_modolavado(self, color):
        self.__color=color #se guarda en atributo privado

    def get_lavadoras(self):
        return self.__lavadoras
        
    def set_lavadoras(self,lavadoras):
        self.__lavadoras=lavadoras#se guarda en atributo privado

    #comportamientos de la refrigeradora
    #metodo heredado
    def Probar_funcionamiento(self):
        super().Probar_funcionamiento()
        print(f"Se estan probando los {self.__modolavado} modos de lavado")
        print("Si funciona correctamente")
        