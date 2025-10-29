"""
Tarea de lectura de humedad en thread separado.

Segun US-011 y US-TECH-003: Sensor de humedad es Observable[float]
que notifica lecturas cada 3 segundos.
"""

import threading
import time
import random
from python_forestacion.patrones.observer.observable import Observable
from python_forestacion.constantes import (
    HUMEDAD_MIN_SENSOR,
    HUMEDAD_MAX_SENSOR,
    INTERVALO_LECTURA_HUMEDAD
)


class HumedadReaderTask(threading.Thread, Observable[float]):
    """
    Tarea que lee humedad en un thread separado.

    Este sensor es Observable[float] que notifica humedad a sus observadores.
    Hereda de threading.Thread para ejecucion concurrente y de Observable[float]
    para implementar el patron Observer con tipo-seguridad.

    Attributes:
        _detenido: Evento para detener el thread de forma segura.
    """

    def __init__(self):
        """
        Inicializa el sensor de humedad.

        Inicializa tanto Thread como Observable[float].
        """
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._detenido = threading.Event()
        self.daemon = True  # Thread daemon para terminacion limpia

    def run(self) -> None:
        """
        Ejecuta el loop de lectura de humedad.

        Lee humedad cada INTERVALO_LECTURA_HUMEDAD segundos
        y notifica a todos los observadores suscritos.
        """
        print("[SENSOR HUM] Iniciado")

        while not self._detenido.is_set():
            # Simular lectura de sensor (humedad aleatoria)
            humedad = random.uniform(HUMEDAD_MIN_SENSOR, HUMEDAD_MAX_SENSOR)

            # Notificar a observadores (patron Observer)
            self.notificar_observadores(humedad)

            # Esperar intervalo antes de siguiente lectura
            time.sleep(INTERVALO_LECTURA_HUMEDAD)

        print("[SENSOR HUM] Detenido")

    def detener(self) -> None:
        """
        Detiene el thread de forma segura.

        Establece el evento de detencion para salir del loop.
        """
        self._detenido.set()