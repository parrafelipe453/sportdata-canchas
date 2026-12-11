"""
tab_horarios.py — Pestaña 1: Canchas y horarios disponibles.
"""
import tkinter as tk
from tkinter import ttk

from modelo import CanchaSintetica, canchas


def crear_tab_horarios(notebook):
    """Construye la pestaña de visualización de canchas y horarios."""
    frame = ttk.Frame(notebook, padding=10)
    notebook.add(frame, text="  Canchas y horarios  ")

    # ── Filtro por hora ───────────────────────────────
    filtro_frame = ttk.Frame(frame)
    filtro_frame.pack(fill="x", pady=(0, 8))

    ttk.Label(filtro_frame, text="Filtrar por hora:").pack(side="left")
    combo_filtro = ttk.Combobox(filtro_frame, state="readonly", width=14)
    combo_filtro["values"] = ["Todas"] + CanchaSintetica.HORARIOS
    combo_filtro.set("Todas")
    combo_filtro.pack(side="left", padx=(8, 0))

    # ── Tabla principal ───────────────────────────────
    tree = ttk.Treeview(
        frame,
        columns=("cancha", "precio", "libres", "ocupadas"),
        show="headings",
        height=7,
    )
    tree.heading("cancha", text="Cancha")
    tree.heading("precio", text="Precio / hora")
    tree.heading("libres", text="Horas libres")
    tree.heading("ocupadas", text="Horas ocupadas")
    tree.column("cancha", width=190)
    tree.column("precio", width=120, anchor="center")
    tree.column("libres", width=100, anchor="center")
    tree.column("ocupadas", width=100, anchor="center")
    tree.pack(fill="x")

    # ── Detalle de horarios ───────────────────────────
    detalle_frame = ttk.LabelFrame(frame, text="Horarios de la cancha seleccionada", padding=8)
    detalle_frame.pack(fill="both", expand=True, pady=(8, 0))

    lbl_detalle = tk.Text(detalle_frame, height=5, state="disabled",
                          font=("Consolas", 9), bg="#fafafa", wrap="word")
    lbl_detalle.pack(fill="both", expand=True)
    lbl_detalle.tag_configure("libre", foreground="#2e7d32")
    lbl_detalle.tag_configure("ocupada", foreground="#c62828")

    # ── Funciones ─────────────────────────────────────
    def actualizar_tabla(*_args):
        tree.delete(*tree.get_children())
        filtro = combo_filtro.get()

        for c in canchas:
            if filtro == "Todas":
                libres = len(c.horas_disponibles())
                ocupadas = len(CanchaSintetica.HORARIOS) - libres
            else:
                if c.horarios.get(filtro, False):
                    libres, ocupadas = 1, 0
                else:
                    libres, ocupadas = 0, 1

            tree.insert("", "end", values=(
                c.nombre,
                f"$ {c.precio:,.0f}",
                libres,
                ocupadas,
            ))

    def mostrar_detalle(_event):
        seleccion = tree.selection()
        if not seleccion:
            return
        idx = tree.index(seleccion[0])
        c = canchas[idx]

        lbl_detalle.config(state="normal")
        lbl_detalle.delete("1.0", "end")
        for h in CanchaSintetica.HORARIOS:
            if c.horarios[h]:
                lbl_detalle.insert("end", f"  {h}: Libre", "libre")
            else:
                lbl_detalle.insert("end", f"  {h}: Ocupada", "ocupada")
            lbl_detalle.insert("end", "    ")
        lbl_detalle.config(state="disabled")

    combo_filtro.bind("<<ComboboxSelected>>", actualizar_tabla)
    tree.bind("<<TreeviewSelect>>", mostrar_detalle)
    actualizar_tabla()

    # Devolver la función para que otras pestañas la llamen
    return actualizar_tabla
