import tkinter as tk
from tkinter import messagebox


class LoginVentana(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Consultorio Médico - Inicio de sesión")
        self.geometry("450x350")
        self.resizable(False, False)

        self.crear_interfaz()

    def crear_interfaz(self):

        titulo = tk.Label(
            self,
            text="CONSULTORIO MÉDICO",
            font=("Arial", 20, "bold")
        )
        titulo.pack(pady=30)

        formulario = tk.Frame(self)
        formulario.pack(pady=10)

        etiqueta_usuario = tk.Label(
            formulario,
            text="Usuario:",
            font=("Arial", 12)
        )
        etiqueta_usuario.grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
            sticky="e"
        )

        self.entrada_usuario = tk.Entry(
            formulario,
            font=("Arial", 12),
            width=22
        )
        self.entrada_usuario.grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )

        etiqueta_contrasena = tk.Label(
            formulario,
            text="Contraseña:",
            font=("Arial", 12)
        )
        etiqueta_contrasena.grid(
            row=1,
            column=0,
            padx=10,
            pady=10,
            sticky="e"
        )

        self.entrada_contrasena = tk.Entry(
            formulario,
            font=("Arial", 12),
            width=22,
            show="*"
        )
        self.entrada_contrasena.grid(
            row=1,
            column=1,
            padx=10,
            pady=10
        )

        boton_ingresar = tk.Button(
            self,
            text="Iniciar sesión",
            font=("Arial", 12),
            width=18,
            command=self.iniciar_sesion
        )
        boton_ingresar.pack(pady=15)

        boton_salir = tk.Button(
            self,
            text="Salir",
            font=("Arial", 12),
            width=18,
            command=self.salir
        )
        boton_salir.pack()

    def iniciar_sesion(self):

        usuario = self.entrada_usuario.get().strip()
        contrasena = self.entrada_contrasena.get().strip()

        if usuario == "" or contrasena == "":
            messagebox.showwarning(
                "Campos incompletos",
                "Escribe el usuario y la contraseña."
            )
            return

        if usuario == "admin" and contrasena == "1234":
            messagebox.showinfo(
                "Acceso correcto",
                "Bienvenido al sistema."
            )
        else:
            messagebox.showerror(
                "Acceso incorrecto",
                "Usuario o contraseña incorrectos."
            )

    def salir(self):

        confirmar = messagebox.askyesno(
            "Salir",
            "¿Deseas cerrar la aplicación?"
        )

        if confirmar:
            self.destroy()