from servicio import Servicio

class Asesoria(Servicio):

    def __init__(
        self,
        codigo,
        nombre,
        tarifa_base,
        especialidad,
        horas
    ):

        super().__init__(
            codigo,
            nombre,
            tarifa_base
        )

        self.especialidad = especialidad
        self.horas = horas

        self.validar_parametros()

    def validar_parametros(self):

        if self.horas <= 0:
            raise ValueError(
                "Las horas deben ser mayores a 0"
            )

    def calcular_costo(self):

        return self.tarifa_base * self.horas

    def describir_servicio(self):

        return (
            f"Asesoría en "
            f"{self.especialidad}"
        )