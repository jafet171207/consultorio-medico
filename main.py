import tkinter as tk

ventana = tk.Tk()
ventana.title("Consultorio Médico")
ventana.geometry("800x500")

titulo = tk.Label(
    ventana,
    text="Sistema de Consultorio Médico",
    font=("Arial", 22)
)
titulo.pack(pady=40)

ventana.mainloop()