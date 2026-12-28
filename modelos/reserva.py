from datetime import date, datetime, time


class Reserva:
    """Entidad de dominio que representa una reserva de restaurante."""

    MAX_PERSONAS = 20
    ESTADOS_VALIDOS = {"Pendiente", "Confirmada", "Cancelada", "Completada"}

    def __init__(
        self,
        id_cliente,
        fecha,
        hora,
        cant_personas,
        estado="Pendiente",
        observaciones="",
        fecha_creacion=None,
        id_reserva=None,
    ):
        self._id_reserva = id_reserva
        self._fecha_creacion = fecha_creacion or datetime.now()
        self.id_cliente = id_cliente
        self.fecha = fecha
        self.hora = hora
        self.cant_personas = cant_personas
        self.estado = estado
        self.observaciones = observaciones

    @property
    def id_reserva(self):
        return self._id_reserva

    @id_reserva.setter
    def id_reserva(self, value):
        self._id_reserva = value

    @property
    def id_cliente(self):
        return self._id_cliente

    @id_cliente.setter
    def id_cliente(self, value):
        if value is None:
            raise ValueError("La reserva debe pertenecer a un cliente.")
        self._id_cliente = value

    @property
    def fecha(self):
        return self._fecha

    @fecha.setter
    def fecha(self, value):
        if not isinstance(value, date) or isinstance(value, datetime):
            raise ValueError("La fecha debe ser válida (formato AAAA-MM-DD).")
        self._fecha = value

    @property
    def hora(self):
        return self._hora

    @hora.setter
    def hora(self, value):
        if not isinstance(value, time):
            raise ValueError("La hora debe ser válida (formato HH:MM).")
        self._hora = value

    @property
    def cant_personas(self):
        return self._cant_personas

    @cant_personas.setter
    def cant_personas(self, value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("La cantidad de personas debe ser un número entero.")
        if not 1 <= value <= self.MAX_PERSONAS:
            raise ValueError(
                f"La cantidad de personas debe ser entre 1 y {self.MAX_PERSONAS}."
            )
        self._cant_personas = value

    @property
    def estado(self):
        return self._estado

    @estado.setter
    def estado(self, value):
        if value not in self.ESTADOS_VALIDOS:
            raise ValueError(
                f"Estado inválido. Use uno de: {', '.join(sorted(self.ESTADOS_VALIDOS))}."
            )
        self._estado = value

    @property
    def observaciones(self):
        return self._observaciones

    @observaciones.setter
    def observaciones(self, value):
        self._observaciones = (value or "").strip()

    @property
    def fecha_creacion(self):
        return self._fecha_creacion

    def crear(self):
        return self.id_cliente is not None and self.cant_personas > 0

    def actualizar_estado(self):
        return self.estado in self.ESTADOS_VALIDOS
