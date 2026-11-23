from servicio import Servicio

class ReservaSala(Servicio):

    def __init__(
        self,
        codigo,
        nombre,
        tarifa_base,
        capacidad,
        horas
    ):

        super().__init__(
            codigo,
            nombre,
            tarifa_base
        )

        self.capacidad = capacidad
        self.horas = horas

        self.validar_parametros()

    def validar_parametros(self):

        if self.capacidad <= 0:
            raise ValueError(
                "La capacidad debe ser mayor a 0"
            )

        if self.horas <= 0:
            raise ValueError(
                "Las horas deben ser mayores a 0"
            )

    def calcular_costo(self):

        return self.tarifa_base * self.horas

    def describir_servicio(self):

        return (
            f"Sala para {self.capacidad} personas"
        )