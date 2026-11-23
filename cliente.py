import re

from excepciones import (
    ClienteInvalidoError,
    CorreoInvalidoError
)

class Cliente:

    def __init__(self, nombre, documento, correo, telefono):

        if not nombre.strip():
            raise ClienteInvalidoError(
                "El nombre está vacío"
            )

        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(patron, correo):
            raise CorreoInvalidoError(
                "Correo inválido"
            )

        self.__nombre = nombre
        self.__documento = documento
        self.__correo = correo
        self.__telefono = telefono

    def mostrar_info(self):
        print(
            f"Cliente: {self.__nombre}"
        )