import tkinter as tk

from views.login import LoginVentana
from views.menu import MenuPrincipal


class Aplicacion:
    """Controla la navegación entre las interfaces."""

    def __init__(self) -> None:
        self.ventana = tk.Tk()
        self.pantalla_actual = None

        self.mostrar_login()

    def limpiar_pantalla(self) -> None:
        if self.pantalla_actual is not None:
            self.pantalla_actual.destroy()

    def mostrar_login(self) -> None:
        self.limpiar_pantalla()

        self.pantalla_actual = LoginVentana(
            ventana=self.ventana,
            al_iniciar_sesion=self.mostrar_menu
        )

    def mostrar_menu(self, usuario: str) -> None:
        self.limpiar_pantalla()

        self.pantalla_actual = MenuPrincipal(
            ventana=self.ventana,
            usuario=usuario,
            al_cerrar_sesion=self.mostrar_login
        )

    def ejecutar(self) -> None:
        self.ventana.mainloop()


def main() -> None:
    aplicacion = Aplicacion()
    aplicacion.ejecutar()


if __name__ == "__main__":
    main()