from cliente import Cliente
from reserva_sala import ReservaSala
from alquiler_equipo import AlquilerEquipo
from asesoria import Asesoria
from reserva import Reserva

import logging

logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("=" * 50)
print("SOFTWARE FJ")
print("Sistema Integral de Gestión")
print("=" * 50)

# OPERACIÓN 1
print("\nOPERACIÓN 1 - Cliente válido")

try:
    cliente1 = Cliente(
        "Juan Perez",
        "12345",
        "juan@gmail.com",
        "3001234567"
    )

    print("Cliente registrado correctamente")
    logging.info("Cliente 1 registrado")

except Exception as e:
    print("Error:", e)
    logging.error(str(e))


# OPERACIÓN 2
print("\nOPERACIÓN 2 - Segundo cliente válido")

try:
    cliente2 = Cliente(
        "Maria Torres",
        "45678",
        "maria@gmail.com",
        "3119876543"
    )

    print("Cliente registrado correctamente")
    logging.info("Cliente 2 registrado")

except Exception as e:
    print("Error:", e)
    logging.error(str(e))


# OPERACIÓN 3
print("\nOPERACIÓN 3 - Cliente inválido")

try:
    cliente3 = Cliente(
        "Carlos",
        "78945",
        "correo_invalido",
        "3001112222"
    )

except Exception as e:

    print("Error controlado:", e)
    logging.error(
        f"Cliente inválido: {e}"
    )


# OPERACIÓN 4
print("\nOPERACIÓN 4 - Servicio Sala")

try:

    sala = ReservaSala(
        "S01",
        "Sala Empresarial",
        50000,
        20,
        4
    )

    print(
        sala.describir_servicio()
    )

    print(
        "Costo:",
        sala.calcular_costo()
    )

    logging.info(
        "Servicio Sala creado"
    )

except Exception as e:
    print("Error:", e)
    logging.error(str(e))


# OPERACIÓN 5
print("\nOPERACIÓN 5 - Alquiler Equipo")

try:

    equipo = AlquilerEquipo(
        "E01",
        "Computadores",
        100000,
        "Computador",
        3
    )

    print(
        equipo.describir_servicio()
    )

    print(
        "Costo:",
        equipo.calcular_costo()
    )

    logging.info(
        "Servicio Equipo creado"
    )

except Exception as e:
    print("Error:", e)
    logging.error(str(e))


# OPERACIÓN 6
print("\nOPERACIÓN 6 - Asesoría")

try:

    asesoria = Asesoria(
        "A01",
        "Asesoría Python",
        80000,
        "Programación",
        2
    )

    print(
        asesoria.describir_servicio()
    )

    print(
        "Costo:",
        asesoria.calcular_costo()
    )

    logging.info(
        "Servicio Asesoría creado"
    )

except Exception as e:
    print("Error:", e)
    logging.error(str(e))


# OPERACIÓN 7
print("\nOPERACIÓN 7 - Servicio incorrecto")

try:

    sala_error = ReservaSala(
        "S02",
        "Sala Error",
        50000,
        -10,
        2
    )

except Exception as e:

    print(
        "Error controlado:",
        e
    )

    logging.error(
        f"Servicio inválido: {e}"
    )


# OPERACIÓN 8
print("\nOPERACIÓN 8 - Reserva exitosa")

try:

    reserva1 = Reserva(
        cliente1,
        sala,
        4
    )

    reserva1.confirmar()

    reserva1.mostrar_reserva()

    logging.info(
        "Reserva confirmada"
    )

except Exception as e:

    print("Error:", e)

    logging.error(str(e))


# OPERACIÓN 9
print("\nOPERACIÓN 9 - Reserva cancelada")

try:

    reserva2 = Reserva(
        cliente2,
        equipo,
        2
    )

    reserva2.cancelar()

    print(
        "Reserva cancelada correctamente"
    )

    logging.info(
        "Reserva cancelada"
    )

except Exception as e:

    print("Error:", e)

    logging.error(str(e))


# OPERACIÓN 10
print(
    "\nOPERACIÓN 10 - Confirmar reserva cancelada"
)

try:

    reserva2.confirmar()

except Exception as e:

    print(
        "Error controlado:",
        e
    )

    logging.error(
        f"Reserva fallida: {e}"
    )


print("\n")
print("=" * 50)
print("PRUEBAS FINALIZADAS")
print("=" * 50)