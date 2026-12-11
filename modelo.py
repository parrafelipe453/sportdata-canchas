"""
modelo.py — Clase CanchaSintetica (datos y lógica de negocio).
"""


class CanchaSintetica:
    """Representa una cancha con sus horarios disponibles."""

    HORARIOS = [
        "6:00 AM", "7:00 AM", "8:00 AM", "9:00 AM", "10:00 AM",
        "11:00 AM", "12:00 PM", "1:00 PM", "2:00 PM", "3:00 PM",
        "4:00 PM", "5:00 PM", "6:00 PM", "7:00 PM", "8:00 PM",
        "9:00 PM", "10:00 PM",
    ]

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
        self.horarios = {h: True for h in self.HORARIOS}
        self.reservas = []

    def esta_disponible(self, hora_inicio, horas):
        """Revisa si las franjas consecutivas están libres."""
        idx = self.HORARIOS.index(hora_inicio)
        for i in range(int(horas)):
            if idx + i >= len(self.HORARIOS):
                return False
            if not self.horarios[self.HORARIOS[idx + i]]:
                return False
        return True

    def reservar(self, cliente, hora_inicio, horas):
        """Marca las franjas como ocupadas y guarda la reserva."""
        idx = self.HORARIOS.index(hora_inicio)
        for i in range(int(horas)):
            self.horarios[self.HORARIOS[idx + i]] = False

        subtotal = self.precio * horas
        descuento = subtotal * 0.10 if horas >= 3 else 0
        total = subtotal - descuento

        registro = {
            "cliente": cliente,
            "cancha": self.nombre,
            "hora_inicio": hora_inicio,
            "horas": horas,
            "subtotal": subtotal,
            "descuento": descuento,
            "total": total,
            "activa": True,
            "timer_id": None,
        }
        self.reservas.append(registro)
        return registro

    def cancelar_reserva(self, reserva):
        """Libera las franjas de una reserva y la marca como cancelada."""
        idx = self.HORARIOS.index(reserva["hora_inicio"])
        for i in range(int(reserva["horas"])):
            self.horarios[self.HORARIOS[idx + i]] = True
        reserva["activa"] = False

    def horas_disponibles(self):
        """Devuelve la lista de horarios que siguen libres."""
        return [h for h, libre in self.horarios.items() if libre]


# ── Datos de las canchas ──────────────────────────────
canchas = [
    CanchaSintetica("⚽ CAMPO 1 (Fútbol 5)", 60000),
    CanchaSintetica("⚽ CAMPO 2 (Fútbol 5)", 60000),
    CanchaSintetica("⚽ CAMPO 3 (Fútbol 8)", 70000),
    CanchaSintetica("⚽ CAMPO 4 (Fútbol 8)", 70000),
    CanchaSintetica("⚽ CAMPO 5 (Fútbol 11)", 100000),
    CanchaSintetica("⚽ CAMPO 6 (Fútbol 11)", 100000),
]
