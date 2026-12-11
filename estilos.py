"""
estilos.py — Configuración de la ventana principal y estilos ttk.
"""
import tkinter as tk
from tkinter import ttk


def crear_ventana():
    """Crea y configura la ventana principal. Devuelve (root, notebook)."""
    root = tk.Tk()
    root.title("SportData Solutions — Alquiler de Canchas Sintéticas")
    root.geometry("860x650")
    root.resizable(False, False)
    root.configure(bg="#23b6e2")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TLabel", background="#f0f0f0", font=("Segoe UI", 10))
    style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"), background="#f0f0f0")
    style.configure("TButton", font=("Segoe UI", 10), padding=6)
    style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
    style.configure("Cancel.TButton", font=("Segoe UI", 10, "bold"))

    ttk.Label(root, text="⚽  SPORTDATA SOLUTIONS  ⚽", style="Header.TLabel").pack(pady=(14, 0))
    ttk.Label(root, text="Alquiler de Canchas Sintéticas", font=("Segoe UI", 10)).pack()

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=14, pady=10)

    return root, notebook
