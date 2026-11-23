from excepciones import (
    OperacionNoPermitidaError,
    ReservaInvalidaError
)

class Reserva:

    def __init__(
        self,
        cliente,
        servicio,
        duracion
    ):

        if duracion <= 0:
            raise ReservaInvalidaError(
                "La duración debe ser mayor a 0"
            )

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):

        if self.estado == "Cancelada":
            raise OperacionNoPermitidaError(
                "No se puede confirmar una reserva cancelada"
            )

        self.estado = "Confirmada"

    def cancelar(self):

        self.estado = "Cancelada"

    def procesar(self):

        try:
            self.confirmar()

        except Exception as e:
            raise ReservaInvalidaError(
                "Error al procesar la reserva"
            ) from e

    def mostrar_reserva(self):

        print("\n----- RESERVA -----")
        print("Estado:", self.estado)
        print("Servicio:", self.servicio.nombre)