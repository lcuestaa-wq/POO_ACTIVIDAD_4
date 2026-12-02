import tkinter as tk


class PruebaExcepciones:

    @staticmethod
    def main():
        salida = ""
        
        try:
            salida += "Ingresando al primer try\n"
            cociente = 10000 / 0  
            salida += "Después de la división\n"  
        except ZeroDivisionError: 
            salida += "División por cero\n"
        finally:
            
            salida += "Ingresando al primer finally\n"

        
        try:
            salida += "Ingresando al segundo try\n"
            objeto = None
            objeto.toString()  
            salida += "Imprimiendo objeto\n"
        except ZeroDivisionError:  
            salida += "División por cero\n"
        except Exception:  
            salida += "Ocurrió una excepción\n"
        finally:
            
            salida += "Ingresando al segundo finally\n"

        return salida


class Interfaz:

    def __init__(self, root):
        self.root = root
        self.root.title("PruebaExcepciones")
        self.root.geometry("380x250")

        tk.Button(root, text="Ejecutar", command=self.ejecutar).pack(pady=10)
        self.texto = tk.Text(root, width=42, height=10)
        self.texto.pack(padx=10, pady=5)

    def ejecutar(self):
        self.texto.delete("1.0", tk.END)
        self.texto.insert(tk.END, PruebaExcepciones.main())


if __name__ == "__main__":
    root = tk.Tk()
    app = Interfaz(root)
    root.mainloop()