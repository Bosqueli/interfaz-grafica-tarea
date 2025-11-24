# ELISA MONTSERRAT VILLA ROMÁN
# MATRÍCULA: 391710
# TAREA 7.1 | EJERCICIO DE UNA INTERFAZ GRÁFICA, NÚMERO PAR

from tkinter import *

ventanaPrincipal = Tk()
ventanaPrincipal.geometry("500x500")
ventanaPrincipal.title("Elisa M. Villa Román - 391710")

etiqueta1 = Label(ventanaPrincipal, text="Escribe 'Verde' o 'Azul': ")
etiqueta1.pack()

cajaTexto = Entry(ventanaPrincipal)
cajaTexto.pack()

def cambiar_color():
    texto = cajaTexto.get()
    if texto == "Verde" or texto == "verde" or texto == "VERDE":
        botonColor["fg"] = "green"
    elif texto == "Azul" or texto == "azul" or texto == "AZUL":
        botonColor["fg"] = "blue"

botonColor = Button(ventanaPrincipal, text="Cambiar color", fg="black", highlightbackground="white", command=cambiar_color)
botonColor.pack()

ventanaPrincipal.mainloop()

