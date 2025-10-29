"""
Tarea de lectura de temperatura en thread separado.

Segun US-010 y US-TECH-003: Sensor de temperatura es Observable[float]
que notifica lecturas cada 2 segundos.
"""

import threading
import time
import random
from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    TEMP_MIN_SENSOR,
    TEMP_MAX_SENSOR,
    INTERVALO_LECTURA_TEMPERATURA
)


class TemperaturaReaderTask(threading.Thread, Observable[float]):
    """
    Tarea que lee temperatura en un thread separado.

    Este sensor es Observable[float] que notifica temperatura a sus observadores.
    Hereda de threading.Thread para ejecucion concurrente y de Observable[float]
    para implementar el patron Observer con tipo-seguridad.

    Attributes:
        _detenido: Evento para detener el thread de forma segura.
    """

    def __init__(self):
        """
        Inicializa el sensor de temperatura.

        Inicializa tanto Thread como Observable[float].
        """
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon para terminacion limpia

    def run(self) -> None:
        """
        Ejecuta el loop de lectura de temperatura.

        Lee temperatura cada INTERVALO_LECTURA_TEMPERATURA segundos
        y notifica a todos los observadores suscritos.
        """
        print("[SENSOR TEMP] Iniciado")

        while not self._detenido.is_set():
            # Simular lectura de sensor (temperatura aleatoria)
            temperatura = random.uniform(TEMP_MIN_SENSOR, TEMP_MAX_SENSOR)

            # Notificar a observadores (patron Observer)
            self.notificar_observadores(temperatura)

            # Esperar intervalo antes de siguiente lectura
            time.sleep(INTERVALO_LECTURA_TEMPERATURA)

        print("[SENSOR TEMP] Detenido")

    def detener(self) -> None:
        """
        Detiene el thread de forma segura.

        Establece el evento de detencion para salir del loop.
        """
        self._detenido.set()