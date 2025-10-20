from tkinter import *
from tkinter import PhotoImage
import tkinter as tk
from PIL import Image, ImageTk
import random


def juego(jugador):
     
    lista = ["Piedra", "Papel", "Tijera"]

    ordenador=random.choice(lista)
    resultado=""

    if ((jugador=="papel" and ordenador=="Piedra") or 
        (jugador=="tijera" and ordenador=="Papel") or 
        (jugador=="piedra" and ordenador=="Tijera")):
        resultado="Has ganado"
            
    elif ((ordenador=="Papel" and jugador=="piedra") or 
        (ordenador=="Tijera" and jugador=="papel") or 
        (ordenador=="Piedra" and jugador=="tijera")):
        resultado="Has perdido"
    else:
        resultado="Has empatado"

    labelResultado.config(state="normal")
    labelResultado.delete(0, END)
    labelResultado.insert(0, resultado)
    labelResultado.config(state="readonly")

    labelOrdenador.config(state="normal")
    labelOrdenador.delete(0, END)
    labelOrdenador.insert(0, ordenador)
    labelOrdenador.config(state="readonly")

def salir():
    root.destroy()

root=Tk()

resultado=StringVar()

root.geometry("475x500")
root.title("Juego de piedra, papel o tijera")

frameBotones=Frame(root)
frameBotones.grid(row=0, column=0)

frameResultado=Frame(root)
frameResultado.grid(row=0, column=1)

imagen_botones=Image.open("imagenes/piedra.png")
imagen_resize=imagen_botones.resize((100, 100))
imagen_tk=ImageTk.PhotoImage(imagen_resize)

botonPiedra=Button(frameBotones, text="Piedra", background="blue", font=("Arial", 16, "bold"), command=lambda:juego("piedra"))
botonPiedra.config(image=imagen_tk, compound=TOP, padx=20, pady=10)
botonPiedra.image=imagen_tk
botonPiedra.grid(row=0, column=0)

imagen_botones=Image.open("imagenes/papel.png")
imagen_resize=imagen_botones.resize((100, 100))
imagen_tk=ImageTk.PhotoImage(imagen_resize)

botonPapel=Button(frameBotones, text="Papel", background="blue", font=("Arial", 16, "bold"), command=lambda:juego("papel"))
botonPapel.config(image=imagen_tk, compound=TOP, padx=20, pady=10)
botonPapel.image=imagen_tk
botonPapel.grid(row=1, column=0)

imagen_botones=Image.open("imagenes/tijeras.png")
imagen_resize=imagen_botones.resize((100, 100))
imagen_tk=ImageTk.PhotoImage(imagen_resize)

botonTijeras=Button(frameBotones, text="Tijera", background="blue", font=("Arial", 16, "bold"), command=lambda:juego("tijera"))
botonTijeras.config(image=imagen_tk, compound=TOP, padx=20, pady=10)
botonTijeras.image=imagen_tk
botonTijeras.grid(row=3, column=0)

labelTexto=Label(frameResultado, font=("Arial", 16, "bold"), text="El ordenador a escogido:")
labelTexto.grid(row=0, column=0)

labelOrdenador=Entry(frameResultado, font=("Arial", 20, "bold"))
labelOrdenador.config(state="readonly", justify="center")
labelOrdenador.grid(row=1, column=0, pady=30)

labelResultado=Entry(frameResultado, textvariable=resultado, font=("Arial", 20, "bold"))
labelResultado.config(state="readonly", justify="center") 
labelResultado.grid(row=2, column=0, pady=30)

imagen_botones=Image.open("imagenes/salida.png")
imagen_resize=imagen_botones.resize((70, 70))
imagen_tk=ImageTk.PhotoImage(imagen_resize)

botonSalir=Button(frameResultado, text="Salir", font=("Arial", 16, "bold"), command=lambda:salir())
botonSalir.config(image=imagen_tk, compound=TOP, padx=20, pady=10)
botonSalir.image=imagen_tk
botonSalir.grid(row=3, column=0)

root.mainloop()
