import tkinter as tk
from tkinter import messagebox


class Programador:

    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos


class EquipoMaratonProgramacion:

    def __init__(self, nombreEquipo, universidad, lenguajeProgramacion):
        self.nombreEquipo = nombreEquipo
        self.universidad = universidad
        self.lenguajeProgramacion = lenguajeProgramacion
        self.tamañoEquipo = 0
        self.programadores = []

    def estáLleno(self):
        return self.tamañoEquipo == 3

    def añadir(self, programador):
        if self.estáLleno():
            raise Exception("El equipo está completo. No se pudo agregar programador.")
        self.programadores.append(programador)
        self.tamañoEquipo += 1

    @staticmethod
    def validarCampo(campo):
        for j in range(len(campo)):
            c = campo[j]
            if c.isdigit():
                raise Exception("El nombre no puede tener dígitos.")
        if len(campo) > 20:
            raise Exception("La longitud no debe ser superior a 20 caracteres.")


class Interfaz:

    def __init__(self, root):
        self.root = root
        self.root.title("EquipoMaratónProgramación")
        self.root.geometry("430x400")
        self.equipo = None

        tk.Label(root, text="Nombre del equipo =").grid(row=0, column=0, padx=8, pady=4, sticky="e")
        self.entry_equipo = tk.Entry(root)
        self.entry_equipo.grid(row=0, column=1, pady=4)

        tk.Label(root, text="Universidad =").grid(row=1, column=0, padx=8, pady=4, sticky="e")
        self.entry_uni = tk.Entry(root)
        self.entry_uni.grid(row=1, column=1, pady=4)

        tk.Label(root, text="Lenguaje de programación =").grid(row=2, column=0, padx=8, pady=4, sticky="e")
        self.entry_lang = tk.Entry(root)
        self.entry_lang.grid(row=2, column=1, pady=4)

        tk.Button(root, text="Crear Equipo", command=self.crear_equipo).grid(row=3, column=0, columnspan=2, pady=6)

        tk.Label(root, text="Nombre del integrante =").grid(row=4, column=0, padx=8, pady=4, sticky="e")
        self.entry_nom = tk.Entry(root)
        self.entry_nom.grid(row=4, column=1, pady=4)

        tk.Label(root, text="Apellidos del integrante =").grid(row=5, column=0, padx=8, pady=4, sticky="e")
        self.entry_ape = tk.Entry(root)
        self.entry_ape.grid(row=5, column=1, pady=4)

        tk.Button(root, text="Añadir Integrante", command=self.agregar).grid(row=6, column=0, columnspan=2, pady=6)

        self.texto = tk.Text(root, width=48, height=8)
        self.texto.grid(row=7, column=0, columnspan=2, padx=10, pady=8)

    def crear_equipo(self):
        self.equipo = EquipoMaratonProgramacion(
            self.entry_equipo.get(),
            self.entry_uni.get(),
            self.entry_lang.get()
        )
        self.texto.delete("1.0", tk.END)
        self.texto.insert(tk.END, "Equipo creado: " + self.equipo.nombreEquipo + "\n")

    def agregar(self):
        if self.equipo is None:
            messagebox.showwarning("Aviso", "Primero cree el equipo")
            return
        try:
            nombreProgramador = self.entry_nom.get()
            EquipoMaratonProgramacion.validarCampo(nombreProgramador)
            apellidosProgramador = self.entry_ape.get()
            EquipoMaratonProgramacion.validarCampo(apellidosProgramador)

            programador = Programador(nombreProgramador, apellidosProgramador)
            self.equipo.añadir(programador)
            self.texto.insert(tk.END, nombreProgramador + " " + apellidosProgramador + "\n")
            self.entry_nom.delete(0, tk.END)
            self.entry_ape.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Excepción", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = Interfaz(root)
    root.mainloop()