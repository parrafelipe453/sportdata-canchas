"""
main.py — Punto de entrada. Arma la ventana y conecta las pestañas.

Ejecutar:  python main.py
"""
from estilos import crear_ventana
from tab_horarios import crear_tab_horarios
from tab_alquilar import crear_tab_alquilar
from tab_reservas import crear_tab_reservas


def main():
    root, notebook = crear_ventana()

    # Pestaña 1: Canchas y horarios
    actualizar_tabla = crear_tab_horarios(notebook)

    # Pestaña 3 primero (necesitamos su callback para la pestaña 2)
    actualizar_reservas = crear_tab_reservas(notebook, root, actualizar_tabla)

    # Pestaña 2: Alquilar — recibe los callbacks de las otras dos
    crear_tab_alquilar(notebook, actualizar_tabla, actualizar_reservas)

    # Reordenar pestañas: Horarios, Alquilar, Reservas
    notebook.insert(1, notebook.tabs()[2])

    root.mainloop()


if __name__ == "__main__":
    main()
