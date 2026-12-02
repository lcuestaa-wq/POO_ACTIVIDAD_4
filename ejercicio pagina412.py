import math
import tkinter as tk


class CalculosNumericos:

    @staticmethod
    def calcularLogaritmoNeperiano(valor):
        try:
            if valor < 0:
                raise ArithmeticError("El valor debe ser un número positivo")
            resultado = math.log(valor)
            return "Logaritmo = " + str(resultado)
        except ArithmeticError:
            return "El valor debe ser un número positivo para calcular el logaritmo"
        except ValueError:
            return "El valor debe ser numérico para calcular el logaritmo"

    @staticmethod
    def calcularRaizCuadrada(valor):
        try:
            if valor < 0:
                raise ArithmeticError("El valor debe ser un número positivo")
            resultado = math.sqrt(valor)
            return "Raiz cuadrada = " + str(resultado)
        except ArithmeticError:
            return "El valor debe ser un número positivo para calcular la raíz cuadrada"
        except ValueError:
            return "El valor debe ser numérico para calcular la raíz cuadrada"


class Interfaz:

    def __init__(self, root):
        self.root = root
        self.root.title("CálculosNuméricos")
        self.root.geometry("420x220")

        tk.Label(root, text="Valor numérico =").pack(pady=8)
        self.entry_valor = tk.Entry(root)
        self.entry_valor.pack(pady=4)

        tk.Button(root, text="Calcular", command=self.ejecutar).pack(pady=8)

        self.lbl_log = tk.Label(root, text="")
        self.lbl_log.pack(pady=4)

        self.lbl_raiz = tk.Label(root, text="")
        self.lbl_raiz.pack(pady=4)

    def ejecutar(self):
        try:
            valor = float(self.entry_valor.get())
            self.lbl_log.config(text=CalculosNumericos.calcularLogaritmoNeperiano(valor))
            self.lbl_raiz.config(text=CalculosNumericos.calcularRaizCuadrada(valor))
        except ValueError:
            self.lbl_log.config(text="El valor debe ser numérico para calcular el logaritmo")
            self.lbl_raiz.config(text="El valor debe ser numérico para calcular la raíz cuadrada")


if __name__ == "__main__":
    root = tk.Tk()
    app = Interfaz(root)
    root.mainloop()