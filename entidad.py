from abc import ABC, abstractmethod
from datetime import datetime

class Entidad(ABC):

    def __init__(self, id):
        self._id = id
        self._fecha_creacion = datetime.now()

    @abstractmethod
    def mostrar_info(self):
        pass