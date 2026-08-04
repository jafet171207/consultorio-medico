import tkinter as tk
from tkinter import messagebox
from typing import Callable, Optional


class LoginVentana(tk.Frame):
    """Interfaz de inicio de sesión del sistema."""

    def __init__(
        self,
        ventana: tk.Tk,
        al_iniciar_sesion: Optional[Callable[[str], None]] = None
    ) -> None:
        super().__init__(ventana)

        self.ventana = ventana
        self.al_iniciar_sesion = al_iniciar_sesion

        self.usuario_var = tk.StringVar()
        self.contrasena_var = tk.StringVar()
        self.mostrar_contrasena_var = tk.BooleanVar(value=False)

        self.configurar_ventana()
        self.crear_interfaz()

    def configurar_ventana(self) -> None:
        self.ventana.title("Consultorio Médico - Inicio de sesión")
        self.ventana.geometry("520x430")
        self.ventana.minsize(520, 430)
        self.ventana.resizable(False, False)

        self.ventana.configure(bg="#EAF4F8")
        self.ventana.protocol("WM_DELETE_WINDOW", self.salir)

        self.centrar_ventana()

    def centrar_ventana(self) -> None:
        self.ventana.update_idletasks()

        ancho = 520
        alto = 430

        pantalla_ancho = self.ventana.winfo_screenwidth()
        pantalla_alto = self.ventana.winfo_screenheight()

        posicion_x = (pantalla_ancho // 2) - (ancho // 2)
        posicion_y = (pantalla_alto // 2) - (alto // 2)

        self.ventana.geometry(
            f"{ancho}x{alto}+{posicion_x}+{posicion_y}"
        )

    def crear_interfaz(self) -> None:
        self.pack(fill="both", expand=True)
        self.configure(bg="#EAF4F8")

        encabezado = tk.Frame(self, bg="#1F6F8B", height=105)
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        titulo = tk.Label(
            encabezado,
            text="CONSULTORIO MÉDICO",
            font=("Arial", 21, "bold"),
            bg="#1F6F8B",
            fg="white"
        )
        titulo.pack(pady=(22, 4))

        subtitulo = tk.Label(
            encabezado,
            text="Sistema de gestión de pacientes y citas",
            font=("Arial", 10),
            bg="#1F6F8B",
            fg="white"
        )
        subtitulo.pack()

        formulario = tk.Frame(
            self,
            bg="white",
            padx=35,
            pady=25,
            highlightthickness=1,
            highlightbackground="#C8D6DC"
        )
        formulario.pack(pady=28)

        etiqueta_usuario = tk.Label(
            formulario,
            text="Usuario",
            font=("Arial", 11, "bold"),
            bg="white",
            anchor="w"
        )
        etiqueta_usuario.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 5)
        )

        self.entrada_usuario = tk.Entry(
            formulario,
            textvariable=self.usuario_var,
            font=("Arial", 12),
            width=30,
            relief="solid",
            bd=1
        )
        self.entrada_usuario.grid(
            row=1,
            column=0,
            columnspan=2,
            ipady=6,
            pady=(0, 15)
        )

        etiqueta_contrasena = tk.Label(
            formulario,
            text="Contraseña",
            font=("Arial", 11, "bold"),
            bg="white",
            anchor="w"
        )
        etiqueta_contrasena.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(0, 5)
        )

        self.entrada_contrasena = tk.Entry(
            formulario,
            textvariable=self.contrasena_var,
            font=("Arial", 12),
            width=30,
            show="*",
            relief="solid",
            bd=1
        )
        self.entrada_contrasena.grid(
            row=3,
            column=0,
            columnspan=2,
            ipady=6
        )

        mostrar_contrasena = tk.Checkbutton(
            formulario,
            text="Mostrar contraseña",
            variable=self.mostrar_contrasena_var,
            command=self.cambiar_visibilidad_contrasena,
            font=("Arial", 9),
            bg="white",
            activebackground="white",
            cursor="hand2"
        )
        mostrar_contrasena.grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(5, 18)
        )

        boton_ingresar = tk.Button(
            formulario,
            text="Iniciar sesión",
            command=self.iniciar_sesion,
            font=("Arial", 11, "bold"),
            width=15,
            bg="#1F6F8B",
            fg="white",
            activebackground="#15576E",
            activeforeground="white",
            cursor="hand2",
            relief="flat",
            pady=7
        )
        boton_ingresar.grid(
            row=5,
            column=0,
            padx=(0, 7)
        )

        boton_limpiar = tk.Button(
            formulario,
            text="Limpiar",
            command=self.limpiar_campos,
            font=("Arial", 11),
            width=12,
            bg="#DCE9EE",
            fg="#1F2933",
            activebackground="#CADCE3",
            cursor="hand2",
            relief="flat",
            pady=7
        )
        boton_limpiar.grid(
            row=5,
            column=1,
            padx=(7, 0)
        )

        boton_salir = tk.Button(
            self,
            text="Salir del sistema",
            command=self.salir,
            font=("Arial", 10),
            bg="#EAF4F8",
            fg="#A12A2A",
            activebackground="#EAF4F8",
            activeforeground="#771D1D",
            relief="flat",
            cursor="hand2"
        )
        boton_salir.pack()

        self.entrada_usuario.focus_set()

        self.ventana.bind("<Return>", lambda evento: self.iniciar_sesion())
        self.ventana.bind("<Escape>", lambda evento: self.salir())

    def cambiar_visibilidad_contrasena(self) -> None:
        if self.mostrar_contrasena_var.get():
            self.entrada_contrasena.configure(show="")
        else:
            self.entrada_contrasena.configure(show="*")

    def validar_campos(self) -> bool:
        usuario = self.usuario_var.get().strip()
        contrasena = self.contrasena_var.get().strip()

        if not usuario:
            messagebox.showwarning(
                "Campo obligatorio",
                "Escribe el nombre de usuario."
            )
            self.entrada_usuario.focus_set()
            return False

        if not contrasena:
            messagebox.showwarning(
                "Campo obligatorio",
                "Escribe la contraseña."
            )
            self.entrada_contrasena.focus_set()
            return False

        return True

    def iniciar_sesion(self) -> None:
        if not self.validar_campos():
            return

        usuario = self.usuario_var.get().strip()
        contrasena = self.contrasena_var.get().strip()

        # Usuario temporal para probar la interfaz.
        # Después se reemplazará por la consulta a la base de datos.
        usuario_correcto = "admin"
        contrasena_correcta = "1234"

        if usuario == usuario_correcto and contrasena == contrasena_correcta:
            messagebox.showinfo(
                "Acceso correcto",
                f"Bienvenido, {usuario}."
            )

            if self.al_iniciar_sesion:
                self.al_iniciar_sesion(usuario)

            return

        messagebox.showerror(
            "Acceso denegado",
            "El usuario o la contraseña son incorrectos."
        )

        self.contrasena_var.set("")
        self.entrada_contrasena.focus_set()

    def limpiar_campos(self) -> None:
        self.usuario_var.set("")
        self.contrasena_var.set("")
        self.mostrar_contrasena_var.set(False)
        self.entrada_contrasena.configure(show="*")
        self.entrada_usuario.focus_set()

    def salir(self) -> None:
        confirmar = messagebox.askyesno(
            "Salir",
            "¿Deseas cerrar el sistema?"
        )

        if confirmar:
            self.ventana.destroy()