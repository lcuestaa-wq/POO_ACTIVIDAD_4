import tkinter as tk
from tkinter import messagebox


class Vendedor:

    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = 0

    def imprimir(self):
        return (
            "Nombre del vendedor = " + self.nombre + "\n"
            "Apellidos del vendedor = " + self.apellidos + "\n"
            "Edad del vendedor = " + str(self.edad)
        )

    def verificarEdad(self, edad):
        if edad < 18:  
            raise ValueError("El vendedor debe ser mayor de 18 años.")
        if edad >= 0 and edad < 120:  
            self.edad = edad
        else:
            raise ValueError("La edad no puede ser negativa ni mayor a 120.")


class Interfaz:

    def __init__(self, root):
        self.root = root
        self.root.title("Vendedor")
        self.root.geometry("380x250")

        tk.Label(root, text="Nombre del vendedor =").grid(row=0, column=0, padx=8, pady=5, sticky="e")
        self.entry_nombre = tk.Entry(root)
        self.entry_nombre.grid(row=0, column=1, pady=5)

        tk.Label(root, text="Apellidos del vendedor =").grid(row=1, column=0, padx=8, pady=5, sticky="e")
        self.entry_apellidos = tk.Entry(root)
        self.entry_apellidos.grid(row=1, column=1, pady=5)

        tk.Label(root, text="Edad del vendedor =").grid(row=2, column=0, padx=8, pady=5, sticky="e")
        self.entry_edad = tk.Entry(root)
        self.entry_edad.grid(row=2, column=1, pady=5)

        tk.Button(root, text="Verificar e Imprimir", command=self.ejecutar).grid(row=3, column=0, columnspan=2, pady=8)
        self.lbl_salida = tk.Label(root, text="", justify="left")
        self.lbl_salida.grid(row=4, column=0, columnspan=2, pady=5)

    def ejecutar(self):
        try:
            n = self.entry_nombre.get()
            a = self.entry_apellidos.get()
            vendedor = Vendedor(n, a)
            e = int(self.entry_edad.get())
            vendedor.verificarEdad(e)
            self.lbl_salida.config(text=vendedor.imprimir())
        except ValueError as ex:
            self.lbl_salida.config(text="")
            messagebox.showerror("Excepción", str(ex))


if __name__ == "__main__":
    root = tk.Tk()
    app = Interfaz(root)
    root.mainloop()