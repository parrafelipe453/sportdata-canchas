"""
tab_alquilar.py — Pestaña 2: Formulario para alquilar cancha.
"""
import tkinter as tk
from tkinter import ttk, messagebox

from modelo import canchas


def crear_tab_alquilar(notebook, actualizar_tabla, actualizar_reservas):
    """Construye la pestaña de alquiler. Recibe callbacks de las otras tabs."""
    frame = ttk.Frame(notebook, padding=10)
    notebook.add(frame, text="  Alquilar cancha  ")

    # ── Formulario ────────────────────────────────────
    form = ttk.LabelFrame(frame, text="Datos de la reserva", padding=12)
    form.pack(fill="x", pady=(0, 8))

    ttk.Label(form, text="Cancha:").grid(row=0, column=0, sticky="w", pady=4)
    combo_cancha = ttk.Combobox(form, state="readonly", width=38)
    combo_cancha["values"] = [
        f"{i+1}. {c.nombre}  ($ {c.precio:,.0f}/h)" for i, c in enumerate(canchas)
    ]
    combo_cancha.grid(row=0, column=1, pady=4, padx=(8, 0))

    ttk.Label(form, text="Cliente:").grid(row=1, column=0, sticky="w", pady=4)
    entry_cliente = ttk.Entry(form, width=41)
    entry_cliente.grid(row=1, column=1, pady=4, padx=(8, 0))

    ttk.Label(form, text="Hora inicio:").grid(row=2, column=0, sticky="w", pady=4)
    combo_hora = ttk.Combobox(form, state="readonly", width=38)
    combo_hora.grid(row=2, column=1, pady=4, padx=(8, 0))

    ttk.Label(form, text="Horas a jugar:").grid(row=3, column=0, sticky="w", pady=4)
    spin_horas = ttk.Spinbox(form, from_=1, to=8, width=10)
    spin_horas.set(1)
    spin_horas.grid(row=3, column=1, sticky="w", pady=4, padx=(8, 0))

    def actualizar_horas_disponibles(*_args):
        idx = combo_cancha.current()
        if idx < 0:
            combo_hora["values"] = []
            return
        combo_hora["values"] = canchas[idx].horas_disponibles()
        combo_hora.set("")

    combo_cancha.bind("<<ComboboxSelected>>", actualizar_horas_disponibles)

    # ── Resumen ───────────────────────────────────────
    resumen = tk.Text(frame, height=7, state="disabled",
                      font=("Consolas", 10), bg="#fafafa")
    resumen.pack(fill="x", pady=(0, 8))

    # ── Acciones ──────────────────────────────────────
    def calcular():
        idx = combo_cancha.current()
        if idx < 0:
            messagebox.showwarning("Aviso", "Selecciona una cancha.")
            return

        cliente = entry_cliente.get().strip()
        hora = combo_hora.get()
        if not cliente or not hora:
            messagebox.showwarning("Aviso", "Completa todos los campos.")
            return

        try:
            horas = float(spin_horas.get())
        except ValueError:
            messagebox.showerror("Error", "Las horas deben ser un número.")
            return

        c = canchas[idx]
        if not c.esta_disponible(hora, horas):
            messagebox.showinfo("No disponible",
                                "La cancha no tiene esas horas seguidas libres.")
            return

        subtotal = c.precio * horas
        descuento = subtotal * 0.10 if horas >= 3 else 0
        total = subtotal - descuento

        resumen.config(state="normal")
        resumen.delete("1.0", "end")
        resumen.insert("end", "─── RESUMEN DE PAGO ───\n")
        resumen.insert("end", f"  Cliente:    {cliente}\n")
        resumen.insert("end", f"  Cancha:     {c.nombre}\n")
        resumen.insert("end", f"  Horario:    {hora}  —  {int(horas)} hora(s)\n")
        resumen.insert("end", f"  Subtotal:   $ {subtotal:,.0f}\n")
        resumen.insert("end", f"  Descuento:  $ {descuento:,.0f}\n")
        resumen.insert("end", f"  TOTAL:      $ {total:,.0f}")
        resumen.config(state="disabled")

    def confirmar():
        idx = combo_cancha.current()
        if idx < 0:
            messagebox.showwarning("Aviso", "Primero selecciona una cancha.")
            return

        cliente = entry_cliente.get().strip()
        hora = combo_hora.get()
        if not cliente or not hora:
            messagebox.showwarning("Aviso", "Completa todos los campos.")
            return

        horas = float(spin_horas.get())
        c = canchas[idx]

        if not c.esta_disponible(hora, horas):
            messagebox.showinfo("No disponible",
                                "La cancha no tiene esas horas seguidas libres.")
            return

        subtotal = c.precio * horas
        descuento = subtotal * 0.10 if horas >= 3 else 0
        total = subtotal - descuento

        ok = messagebox.askyesno(
            "Confirmar reserva",
            f"¿Confirmar reserva de {c.nombre} para {cliente}?\n"
            f"Hora: {hora} — {int(horas)} hora(s)\n"
            f"Total: $ {total:,.0f}",
        )
        if ok:
            c.reservar(cliente, hora, horas)
            actualizar_tabla()
            actualizar_reservas()
            actualizar_horas_disponibles()
            messagebox.showinfo("Éxito",
                                "¡RESERVA CON EXITO PARA QUE JUEGUES UN JOGO BONITO ⚽!")

            # Limpiar formulario
            combo_cancha.set("")
            entry_cliente.delete(0, "end")
            combo_hora.set("")
            combo_hora["values"] = []
            spin_horas.set(1)
            resumen.config(state="normal")
            resumen.delete("1.0", "end")
            resumen.config(state="disabled")

    botones = ttk.Frame(frame)
    botones.pack(fill="x")
    ttk.Button(botones, text="Calcular", command=calcular).pack(side="left", padx=(0, 6))
    ttk.Button(botones, text="Confirmar reserva", command=confirmar,
               style="Accent.TButton").pack(side="left")
