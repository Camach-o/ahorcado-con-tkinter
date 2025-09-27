import random
from tkinter import *
from tkinter import messagebox
    
class Ahorcado:
    def __init__(self):

        # Raíz de la ventana
        self.root = Tk()
        self.root.config(bg="#bfb690")
        self.root.title("Ahorcado")
        self.root.geometry("+200+200")

        # Contenedor del dibujo del Ahorcado
        self.canva = Canvas(self.root, background="green", width=350, height=500)
        self.canva.pack(side="left")
        
        # Conetenedor de 'Botones' y 'Palabra'
        self.frame_derecho = Frame(self.root, bg="#bfb690")
        self.frame_derecho.pack(side="right", padx=80)

        # Lista que almacena los Labels que muestran las letras de la palabra
        self.palabra = self.generar_palabra()

        self.ganar = False
        self.fallas = 0
        
    def generar_palabra(self):
        """
            - Busca una palabra para retornarla al inicializador de clase

            - Parametros: 

                Ninguno

            - Retorna:

                .- palabra
        
        """
        
        palabras = ["hola", "amigo", "hermano", "niño", "familia"]
        
    
        return random.choice(palabras)

    def crear_ahorcado(self):
        """
            - Por cada falla genera una parte del dibujo del Ahorcado

            - Parametros: 

                Ninguno

            - Retorna:

                Nada
        
        """

        if self.fallas == 0:
            self.canva.create_line(20, 450, 330, 450, width=20)
        elif self.fallas == 1:
            self.canva.create_line(60, 40, 60, 450, width=15)
        elif self.fallas == 2:
            self.canva.create_line(40, 40, 290, 40, width=15)
        elif self.fallas == 3:
            self.canva.create_line(200, 40, 200, 150, width=10, fill="red")
            self.canva.create_line(200, 150, 200, 300, width=10)
            self.canva.create_oval(190, 90, 210, 160, width=10, outline="red")
            self.canva.create_oval(170, 90, 230, 150, width=10, fill="green")
            self.canva.create_line(200, 170, 150, 250, width=10)
            self.canva.create_line(200, 170, 250, 250, width=10)
            self.canva.create_line(200, 300, 150, 400, width=10)
            self.canva.create_line(200, 300, 250, 400, width=10)

            messagebox.showinfo("Perdiste", "Se han acabado los intentos.\nInicia otro juego.")

            self.reiniciar_juego()
            return

        self.fallas += 1

    def mostrar_letra(self, event):
        """
            - Por cada coincidencia muestra las letra indicada

            - Parametros: 

                event: Evento enviado por el botón 'letra' presionado

            - Retorna:

                Nada
        
        """

        if event.widget.config()["text"][-1].lower() in self.palabra:
            for letra_l in self.palabra_labels:
                if event.widget.config()["text"][-1] == letra_l.config()["text"][-1]:
                    if letra_l.config()["foreground"][-1] == "#8C8369":
                        letra_l.config(foreground="black")
                    else:
                        self.crear_ahorcado()
                        return

            for letra_l in self.palabra_labels:
                if letra_l.config()["foreground"][-1] == "#8C8369":
                    break
            else:
                messagebox.showinfo("GANASTE", "FELICIDADES.\nInicia otro juego.")
                self.reiniciar_juego()
                return
     
        else:
            self.crear_ahorcado()
        
    def crear_botones(self):
        """
            - Por cada falla genera una parte del dibujo del Ahorcado

            - Parametros: 

                Ninguno

            - Retorna:

                Nada
        
        """

        frame_botones = Frame(self.frame_derecho, bg="#bfb690")
        frame_botones.pack(side="top", pady=(0, 15))

        self.abecedario = ["a", "b", "c", "d", "e", "f", 
                           "g", "h", "i", "j", "k", "l", 
                           "m", "n", "ñ", "o", "p", "q", 
                           "r", "s", "t", "u", "v", "w", 
                           "x", "y", "z"]

        for i, letra in enumerate(self.abecedario):
            b = Button(frame_botones, text=letra.upper(), width=8, height=2, relief="ridge", bd=5)
            b.config(font=("Arial Black", 8), bg="#A49976")
            b.bind("<1>", self.mostrar_letra)

            if i in range(0, 6):
                b.grid(row=0, column=i, padx=10, pady=2)
            elif i in range(6, 12):
                b.grid(row=1, column=i-6, padx=10, pady=2)
            elif i in range(12, 18):
                b.grid(row=2, column=i-12, padx=10, pady=2)
            elif i in range(18, 24):
                b.grid(row=3, column=i-18, padx=10, pady=2)
            elif i in range(24, 28):
                b.grid(row=4, column=i-23, padx=10, pady=2)

    def crear_palabra(self):
        """
            - Inicia los widgets donde se muestra la palabra

            - Parametros: 

                Ninguno

            - Retorna:

                Nada
        
        """

        self.frame_palabra = Frame(self.frame_derecho, width=200, height=150)
        self.frame_palabra.config(bd=1, relief="solid", bg="#bfb690")
        self.frame_palabra.pack(side="bottom", pady=(30, 5))

        self.palabra_labels = []

        for i, l in enumerate(self.palabra):
            letra = Label(self.frame_palabra, text=l.upper(), width=5, height=2, 
                          bg="#8C8369", bd=5, foreground="#8C8369", font=("Arial Black", 12))
            if i == 0:
                letra.grid(row=0, column=i, padx=(20, 7), pady=(20, 20))
            elif i == len(self.palabra)-1:
                letra.grid(row=0, column=i, padx=(7, 20), pady=(20, 20))
            else:
                letra.grid(row=0, column=i, padx=7, pady=(20, 20))

            self.palabra_labels.append(letra)

    def reiniciar_juego(self):
        """
            - Restablece los valores y widgets para iniciar otra partida

            - Parametros: 

                Ninguno

            - Retorna:

                Nada
        
        """

        self.canva.destroy()
        self.canva = Canvas(self.root, background="green", width=350, height=500)
        self.canva.pack(side="left")
        
        self.frame_derecho.destroy()
        self.frame_derecho = Frame(self.root, bg="#bfb690")
        self.frame_derecho.pack(side="right", padx=80)

        self.palabra = self.generar_palabra()
        self.fallas = 0

        self.crear_botones()
        self.crear_palabra()
  
    def iniciar_juego(self):
        """
            - Inicia por primera vez el juego

            - Parametros: 

                Ninguno

            - Retorna:

                Nada
        
        """

        self.crear_botones()
        self.crear_palabra()
        self.root.mainloop()
    
if __name__ == "__main__":
    juego = Ahorcado()
    juego.iniciar_juego()