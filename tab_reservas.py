"""
tab_reservas.py — Pestaña 3: Reservas realizadas, cancelar y contador.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from modelo import canchas


def crear_tab_reservas(notebook, root, actualizar_tabla):
    """Construye la pestaña de reservas. Devuelve actualizar_reservas."""
    frame = ttk.Frame(notebook, padding=10)
    notebook.add(frame, text="  Reservas realizadas  ")

    # ── Tabla de reservas ─────────────────────────────
    tree_res = ttk.Treeview(
        frame,
        columns=("cliente", "cancha", "hora", "horas", "total", "estado", "restante"),
        show="headings",
        height=10,
    )
    tree_res.heading("cliente", text="Cliente")
    tree_res.heading("cancha", text="Cancha")
    tree_res.heading("hora", text="Hora inicio")
    tree_res.heading("horas", text="Horas")
    tree_res.heading("total", text="Total")
    tree_res.heading("estado", text="Estado")
    tree_res.heading("restante", text="Tiempo restante")
    tree_res.column("cliente", width=120)
    tree_res.column("cancha", width=160)
    tree_res.column("hora", width=80, anchor="center")
    tree_res.column("horas", width=50, anchor="center")
    tree_res.column("total", width=100, anchor="e")
    tree_res.column("estado", width=80, anchor="center")
    tree_res.column("restante", width=120, anchor="center")
    tree_res.pack(fill="both", expand=True, pady=(0, 8))

    tree_res.tag_configure("activa", foreground="#2e7d32")
    tree_res.tag_configure("cancelada", foreground="#9e9e9e")
    tree_res.tag_configure("en_curso", foreground="#1565c0",
                           font=("Segoe UI", 9, "bold"))
    tree_res.tag_configure("finalizada", foreground="#6a1b9a")

    # ── Funciones internas ────────────────────────────
    def actualizar_reservas():
        sel = tree_res.selection()
        sel_values = tree_res.item(sel[0], "values") if sel else None

        tree_res.delete(*tree_res.get_children())
        for c in canchas:
            for r in c.reservas:
                if not r["activa"]:
                    estado, restante, tag = "Cancelada", "—", "cancelada"
                elif r.get("tiempo_restante") == "⏱ ¡Tiempo!":
                    estado, restante, tag = "Finalizada", "⏱ ¡Tiempo!", "finalizada"
                elif "tiempo_restante" in r:
                    estado, restante, tag = "En curso", r["tiempo_restante"], "en_curso"
                else:
                    estado, restante, tag = "Activa", "Sin iniciar", "activa"

                iid = tree_res.insert("", "end", values=(
                    r["cliente"], r["cancha"], r["hora_inicio"],
                    int(r["horas"]), f"$ {r['total']:,.0f}",
                    estado, restante,
                ), tags=(tag,))

                if sel_values and (
                    r["cliente"] == sel_values[0]
                    and r["cancha"] == sel_values[1]
                    and r["hora_inicio"] == sel_values[2]
                ):
                    tree_res.selection_set(iid)

    def _buscar_reserva_activa(cliente, cancha_nombre, hora):
        """Busca una reserva activa que coincida con los datos."""
        for c in canchas:
            for r in c.reservas:
                if (r["cliente"] == cliente
                        and r["cancha"] == cancha_nombre
                        and r["hora_inicio"] == hora
                        and r["activa"]):
                    return c, r
        return None, None

    # ── Cancelar reserva ──────────────────────────────
    def cancelar_reserva():
        seleccion = tree_res.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona una reserva para cancelar.")
            return

        valores = tree_res.item(seleccion[0], "values")
        estado = valores[5]

        if estado == "Cancelada":
            messagebox.showinfo("Info", "Esta reserva ya fue cancelada.")
            return
        if estado == "Finalizada":
            messagebox.showinfo("Info", "Esta reserva ya terminó, no se puede cancelar.")
            return

        cancha_obj, reserva = _buscar_reserva_activa(valores[0], valores[1], valores[2])
        if not reserva:
            messagebox.showerror("Error", "No se encontró la reserva activa.")
            return

        ok = messagebox.askyesno(
            "Cancelar reserva",
            f"¿Cancelar la reserva de {reserva['cliente']} en {reserva['cancha']}?\n"
            f"Hora: {reserva['hora_inicio']} — {int(reserva['horas'])} hora(s)\n\n"
            "Los horarios quedarán libres de nuevo.",
        )
        if ok:
            if reserva.get("timer_id"):
                root.after_cancel(reserva["timer_id"])
                reserva["timer_id"] = None

            cancha_obj.cancelar_reserva(reserva)
            actualizar_tabla()
            actualizar_reservas()
            messagebox.showinfo("Cancelada",
                                "✅ Reserva cancelada. Los horarios están libres nuevamente.")

    # ── Contador regresivo ────────────────────────────
    def tick_contador(reserva):
        if not reserva["activa"]:
            return

        transcurrido = (datetime.now() - reserva["inicio_real"]).total_seconds()
        restante = reserva["duracion_seg"] - transcurrido

        if restante <= 0:
            reserva["tiempo_restante"] = "⏱ ¡Tiempo!"
            reserva["timer_id"] = None
            actualizar_reservas()
            messagebox.showinfo(
                "Tiempo terminado",
                f"⏱ ¡Se acabó el tiempo de {reserva['cliente']} "
                f"en {reserva['cancha']}!",
            )
            return

        h = int(restante // 3600)
        m = int((restante % 3600) // 60)
        s = int(restante % 60)
        reserva["tiempo_restante"] = f"⏱ {h:02d}:{m:02d}:{s:02d}"
        actualizar_reservas()
        reserva["timer_id"] = root.after(1000, tick_contador, reserva)

    def iniciar_contador():
        seleccion = tree_res.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona una reserva para iniciar el contador.")
            return

        valores = tree_res.item(seleccion[0], "values")
        estado = valores[5]

        if estado == "Cancelada":
            messagebox.showinfo("Info", "No se puede iniciar en una reserva cancelada.")
            return
        if estado == "Finalizada":
            messagebox.showinfo("Info", "Esta reserva ya terminó.")
            return
        if estado == "En curso":
            messagebox.showinfo("Info", "Esta reserva ya tiene el contador corriendo.")
            return

        _, reserva = _buscar_reserva_activa(valores[0], valores[1], valores[2])
        if not reserva:
            messagebox.showerror("Error", "No se encontró la reserva activa.")
            return

        reserva["inicio_real"] = datetime.now()
        reserva["duracion_seg"] = int(reserva["horas"] * 3600)

        messagebox.showinfo(
            "Contador iniciado",
            f"⏱ Contador iniciado para {reserva['cliente']}\n"
            f"Duración: {int(reserva['horas'])} hora(s)",
        )
        tick_contador(reserva)

    # ── Botones ───────────────────────────────────────
    btn_frame = ttk.Frame(frame)
    btn_frame.pack(fill="x")
    ttk.Button(btn_frame, text="❌ Cancelar reserva seleccionada",
               command=cancelar_reserva, style="Cancel.TButton").pack(side="left", padx=(0, 10))
    ttk.Button(btn_frame, text="⏱ Iniciar contador",
               command=iniciar_contador, style="Accent.TButton").pack(side="left")

    actualizar_reservas()
    return actualizar_reservas
