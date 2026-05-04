import customtkinter as ctk
import numpy as np
import matplotlib.pyplot as plt


# funcion para graficar
def graficar():

    dato_m = entrada1.get()
    dato_b = entrada2.get()

    try:
        m = float(dato_m)
        b = float(dato_b)

        x = np.linspace(-10, 10, 100)
        y = m * x + b

        plt.figure()

        plt.plot(x, y)

        # ejes X y Y
        plt.axhline(0, color="black")
        plt.axvline(0, color="black")

        plt.title("Funcion Lineal")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.grid(True)

        plt.show()

        texto.configure(text="Grafica creada correctamente")

    except:
        texto.configure(text="Error, escribe numeros")


# ventana
ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("350x250")
app.title("Grafica Lineal")


# titulo
label1 = ctk.CTkLabel(app, text="f(x) = mx + b")
label1.pack(pady=10)


# entrada para m
entrada1 = ctk.CTkEntry(app, placeholder_text="valor de m")
entrada1.pack(pady=10)


# entrada para b
entrada2 = ctk.CTkEntry(app, placeholder_text="valor de b")
entrada2.pack(pady=10)


# boton
boton = ctk.CTkButton(app, text="Graficar", command=graficar)
boton.pack(pady=10)


# texto resultado
texto = ctk.CTkLabel(app, text="")
texto.pack(pady=10)


app.mainloop()