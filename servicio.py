from abc import ABC, abstractmethod

class Servicio(ABC):

    def __init__(self, codigo, nombre, tarifa_base):
        self.codigo = codigo
        self.nombre = nombre
        self.tarifa_base = tarifa_base

    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass

    @abstractmethod
    def validar_parametros(self):
        pass