import tkinter as tk
from tkinter import ttk
import operaciones as op #importamos el archivo de funciones

#funcion que se ejecutara cuando presione el botón
def calcular():
    try:
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())
        operacion = combo.get()
        if (operacion=="Suma"):
            res = op.suma(n1, n2)
        elif (operacion=="Resta"):
            res= op.resta(n1, n2)
        elif (operacion=="Multiplicación"):
            res= op.multiplicacion(n1, n2)
        elif (operacion=="División"):
            res= op.division(n1, n2)
        else:
            res="Debe seleccionar una operacion"

        resultado.config(text= f"Resultado: {res}")

    except ValueError:
        resultado.config(text="Error: Ingrese solo números")


#Crear la ventana
ventana= tk.Tk()
ventana.title("Calculadora simple")
ventana.geometry("300x300")

#Etiqueta y entrada del numero 1
label1=tk.Label(ventana, text="N1:")
label1.grid(row=0, column=0, padx=5, pady=5, sticky="e")
entrada1= tk.Entry(ventana, text="")
entrada1.grid(row=0, column=1, padx=5, pady=5)

#Etiqueta y entrada del numero 2
label2=tk.Label(ventana, text="N2:")
label2.grid(row=1, column=0, padx=5, pady=5, sticky="e")
entrada2= tk.Entry(ventana, text="")
entrada2.grid(row=1, column=1, padx=5, pady=5)

#Lista desplegable con las operaciones matematicas
etiqueta3= tk.Label(ventana, text="Operación: ")
etiqueta3.grid(row=2, column=0, padx=5, pady=5)
combo = ttk.Combobox(ventana, values=["Suma","Resta","Multiplicación","División"])
combo.grid(row=2, column=1, padx=5, pady=5)

#Botón Calcular
btn = tk.Button(ventana, text="Calcular",command=calcular)
btn.grid(row=3, column=1, padx=5, pady=5)

#Label para mostrar el Resultado
resultado= tk.Label(ventana, text="Resutado: ")
resultado.grid(row=4, column=1,  padx=5, pady=5)


ventana.mainloop()