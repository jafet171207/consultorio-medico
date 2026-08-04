import tkinter as tk
from tkinter import messagebox


class MenuPrincipal(tk.Frame):
    """Menú principal del sistema."""

    def __init__(
        self,
        ventana: tk.Tk,
        usuario: str,
        al_cerrar_sesion
    ) -> None:
        super().__init__(ventana)

        self.ventana = ventana
        self.usuario = usuario
        self.al_cerrar_sesion = al_cerrar_sesion

        self.configurar_ventana()
        self.crear_interfaz()

    def configurar_ventana(self) -> None:
        self.ventana.title("Consultorio Médico - Menú principal")
        self.ventana.geometry("850x560")
        self.ventana.minsize(850, 560)
        self.ventana.resizable(False, False)
        self.ventana.configure(bg="#EAF4F8")

        self.centrar_ventana()

    def centrar_ventana(self) -> None:
        self.ventana.update_idletasks()

        ancho = 850
        alto = 560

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

        encabezado = tk.Frame(
            self,
            bg="#1F6F8B",
            height=95
        )
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        titulo = tk.Label(
            encabezado,
            text="CONSULTORIO MÉDICO",
            font=("Arial", 22, "bold"),
            bg="#1F6F8B",
            fg="white"
        )
        titulo.pack(pady=(18, 2))

        bienvenida = tk.Label(
            encabezado,
            text=f"Sesión iniciada como: {self.usuario}",
            font=("Arial", 10),
            bg="#1F6F8B",
            fg="white"
        )
        bienvenida.pack()

        contenido = tk.Frame(
            self,
            bg="#EAF4F8",
            padx=35,
            pady=30
        )
        contenido.pack(fill="both", expand=True)

        subtitulo = tk.Label(
            contenido,
            text="Selecciona una opción",
            font=("Arial", 17, "bold"),
            bg="#EAF4F8",
            fg="#24343C"
        )
        subtitulo.pack(pady=(0, 25))

        panel_botones = tk.Frame(
            contenido,
            bg="#EAF4F8"
        )
        panel_botones.pack()

        self.crear_boton(
            panel_botones,
            texto="Pacientes",
            fila=0,
            columna=0,
            comando=self.abrir_pacientes
        )

        self.crear_boton(
            panel_botones,
            texto="Citas",
            fila=0,
            columna=1,
            comando=self.abrir_citas
        )

        self.crear_boton(
            panel_botones,
            texto="Expedientes",
            fila=0,
            columna=2,
            comando=self.abrir_expedientes
        )

        self.crear_boton(
            panel_botones,
            texto="Consultas",
            fila=1,
            columna=0,
            comando=self.abrir_consultas
        )

        self.crear_boton(
            panel_botones,
            texto="Tratamientos",
            fila=1,
            columna=1,
            comando=self.abrir_tratamientos
        )

        self.crear_boton(
            panel_botones,
            texto="Usuarios",
            fila=1,
            columna=2,
            comando=self.abrir_usuarios
        )

        boton_cerrar_sesion = tk.Button(
            contenido,
            text="Cerrar sesión",
            command=self.cerrar_sesion,
            font=("Arial", 11, "bold"),
            width=20,
            bg="#A83232",
            fg="white",
            activebackground="#862626",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            pady=9
        )
        boton_cerrar_sesion.pack(pady=(35, 0))

    def crear_boton(
        self,
        contenedor: tk.Frame,
        texto: str,
        fila: int,
        columna: int,
        comando
    ) -> None:
        boton = tk.Button(
            contenedor,
            text=texto,
            command=comando,
            font=("Arial", 12, "bold"),
            width=18,
            height=4,
            bg="white",
            fg="#1F5164",
            activebackground="#D7EAF1",
            activeforeground="#1F5164",
            relief="solid",
            bd=1,
            cursor="hand2"
        )

        boton.grid(
            row=fila,
            column=columna,
            padx=12,
            pady=12
        )

    def abrir_pacientes(self) -> None:
        messagebox.showinfo(
            "Pacientes",
            "Aquí se abrirá el módulo de pacientes."
        )

    def abrir_citas(self) -> None:
        messagebox.showinfo(
            "Citas",
            "Aquí se abrirá el módulo de citas."
        )

    def abrir_expedientes(self) -> None:
        messagebox.showinfo(
            "Expedientes",
            "Aquí se abrirá el módulo de expedientes."
        )

    def abrir_consultas(self) -> None:
        messagebox.showinfo(
            "Consultas",
            "Aquí se abrirá el módulo de consultas."
        )

    def abrir_tratamientos(self) -> None:
        messagebox.showinfo(
            "Tratamientos",
            "Aquí se abrirá el módulo de tratamientos."
        )

    def abrir_usuarios(self) -> None:
        messagebox.showinfo(
            "Usuarios",
            "Aquí se abrirá el módulo de usuarios."
        )

    def cerrar_sesion(self) -> None:
        confirmar = messagebox.askyesno(
            "Cerrar sesión",
            "¿Deseas cerrar la sesión actual?"
        )

        if confirmar:
            self.destroy()
            self.al_cerrar_sesion()