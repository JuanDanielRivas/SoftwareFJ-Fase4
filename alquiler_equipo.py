from servicio import Servicio

class AlquilerEquipo(Servicio):

    def __init__(
        self,
        codigo,
        nombre,
        tarifa_base,
        tipo_equipo,
        cantidad
    ):

        super().__init__(
            codigo,
            nombre,
            tarifa_base
        )

        self.tipo_equipo = tipo_equipo
        self.cantidad = cantidad

        self.validar_parametros()

    def validar_parametros(self):

        if self.cantidad <= 0:
            raise ValueError(
                "La cantidad debe ser mayor a 0"
            )

    def calcular_costo(self):

        return self.tarifa_base * self.cantidad

    def describir_servicio(self):

        return (
            f"Alquiler de {self.cantidad} "
            f"{self.tipo_equipo}"
        )