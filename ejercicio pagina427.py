import tkinter as tk
from tkinter import filedialog


class LeerArchivo:

    @staticmethod
    def leer(nombreArchivo):
        contenido = ""
        try:
            archivo = open(nombreArchivo, "r", encoding="utf-8")
            línea = archivo.readline()
            while línea != "":
                contenido += línea
                línea = archivo.readline()
            archivo.close()
        except IOError:
            contenido = "No se pudo leer el archivo."
        return contenido


class Interfaz:

    def __init__(self, root):
        self.root = root
        self.root.title("LeerArchivo")
        self.root.geometry("450x320")

        frame = tk.Frame(root)
        frame.pack(pady=8)

        self.entry_ruta = tk.Entry(frame, width=32)
        self.entry_ruta.insert(0, "C:/prueba.txt")
        self.entry_ruta.grid(row=0, column=0, padx=5)

        tk.Button(frame, text="Buscar", command=self.buscar).grid(row=0, column=1)
        tk.Button(root, text="Leer Archivo", command=self.ejecutar).pack(pady=5)

        self.texto = tk.Text(root, width=50, height=13)
        self.texto.pack(padx=10, pady=8)

    def buscar(self):
        ruta = filedialog.askopenfilename()
        if ruta:
            self.entry_ruta.delete(0, tk.END)
            self.entry_ruta.insert(0, ruta)

    def ejecutar(self):
        self.texto.delete("1.0", tk.END)
        self.texto.insert(tk.END, LeerArchivo.leer(self.entry_ruta.get()))


if __name__ == "__main__":
    root = tk.Tk()
    app = Interfaz(root)
    root.mainloop()