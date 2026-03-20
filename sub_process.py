import time
from PyQt6.QtCore import QThread, pyqtSignal

# esta clase no sabe cual label manipula si ellibre o la tortuga,
#solo sabe que tiene que mover un label de un punto a otro
# y tambien resive el tiempo que tarda en moverse (si es mas rapido es la liebre )


class SubProceso(QThread):
    actualizar = pyqtSignal(int, int)


    def __int__(self, label, tiempo):
        super().__int__()
        self.label = label
        self.tiempo = tiempo

    def run(self):
        while True:
            x = self.label.x()
            y = self.label.y()

            #programar la logica de la carrera aqui

            if x < 550:
                x +- 10
            else:
                y +-10

            self.actualizar.emit(x,y)
            time.sleep(self.tiempo / 1000.0)
