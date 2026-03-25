import time
from PyQt6.QtCore import QThread, pyqtSignal

# esta clase no sabe cual label manipula si ellibre o la tortuga,
#solo sabe que tiene que mover un label de un punto a otro
# y tambien resive el tiempo que tarda en moverse (si es mas rapido es la liebre )


class SubProceso(QThread):
    actualizar = pyqtSignal(int, int)


    def __init__(self, label, tiempo , tipo):
        super().__init__()
        self.tipo = tipo
        self.label = label
        self.tiempo = tiempo
        
        self.contador = 0
        

    def run(self):
        while True:
            x = self.label.x()
            y = self.label.y()

            #programar la logica de la carrera aqui
        
            if x < 550 and y < 300:
                x+= 10
            elif y < 300:
                y += 10
            elif x != 10 and self.tipo == "tortuga":
                x-=10
            elif x != 400 and self.tipo == "liebre":
                x-=10 
            elif self.contador == 400 and self.tipo == "liebre" and x != 10:
                x -= 10 

                

                    

            self.actualizar.emit(x,y)
            time.sleep(self.tiempo / 1000.0)
            self.contador +=1
            print(f"Tipo{ self.tipo} - {self.contador}")
