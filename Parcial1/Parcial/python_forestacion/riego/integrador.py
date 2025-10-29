"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/__init__.py
# ================================================================================

"""Paquete del sistema de riego automatizado."""

from python_forestacion.riego.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control_riego_task import ControlRiegoTask

__all__ = [
    "TemperaturaReaderTask",
    "HumedadReaderTask",
    "ControlRiegoTask",
]

# ================================================================================
# ARCHIVO 2/4: control_riego_task.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/control_riego_task.py
# ================================================================================

"""
Controlador de riego automatizado.

Segun US-012 y US-TECH-003: Controlador es Observer[float] que recibe
notificaciones de sensores y activa riego cuando se cumplen condiciones.
"""

import threading
import time
from datetime import date
from typing import TYPE_CHECKING

from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.constantes import (
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO,
    INTERVALO_CONTROL_RIEGO,
    TEMP_MIN_SENSOR,
    TEMP_MAX_SENSOR,
    HUMEDAD_MIN_SENSOR,
    HUMEDAD_MAX_SENSOR
)

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.servicios.terrenos.plantacion_service import (
        PlantacionService
    )


class ControlRiegoTask(threading.Thread, Observer[float]):
    """
    Controlador de riego automatizado que observa sensores.

    Este controlador es Observer[float] que recibe notificaciones de temperatura
    y humedad. Riega la plantacion cuando se cumplen las condiciones:
    - Temperatura entre TEMP_MIN_RIEGO y TEMP_MAX_RIEGO
    - Humedad menor a HUMEDAD_MAX_RIEGO

    Attributes:
        _plantacion: Plantacion a regar.
        _plantacion_service: Servicio para regar.
        _ultima_temperatura: Ultima temperatura recibida.
        _ultima_humedad: Ultima humedad recibida.
        _detenido: Evento para detener el thread.
        _lock: Lock para thread-safety en lecturas.
    """

    def __init__(
        self,
        sensor_temperatura: 'TemperaturaReaderTask',
        sensor_humedad: 'HumedadReaderTask',
        plantacion: 'Plantacion',
        plantacion_service: 'PlantacionService'
    ):
        """
        Inicializa el controlador y se suscribe a los sensores.

        Args:
            sensor_temperatura: Sensor de temperatura (Observable).
            sensor_humedad: Sensor de humedad (Observable).
            plantacion: Plantacion a regar.
            plantacion_service: Servicio para operaciones de riego.
        """
        threading.Thread.__init__(self)
        Observer.__init__(self)

        self._plantacion = plantacion
        self._plantacion_service = plantacion_service

        self._ultima_temperatura = 0.0
        self._ultima_humedad = 0.0
        self._detenido = threading.Event()
        self._lock = threading.Lock()

        # Suscribirse a sensores (patron Observer)
        sensor_temperatura.agregar_observador(self)
        sensor_humedad.agregar_observador(self)

        self.daemon = True

    def actualizar(self, evento: float) -> None:
        """
        Recibe notificaciones de sensores (patron Observer).

        Este metodo es llamado automaticamente por los sensores cuando
        hay nuevas lecturas. Determina si es temperatura o humedad
        por el contexto del rango de valores.

        Args:
            evento: Valor del sensor (temperatura o humedad).
        """
        with self._lock:
            # Determinar si es temperatura o humedad por rango
            if TEMP_MIN_SENSOR <= evento <= TEMP_MAX_SENSOR:
                self._ultima_temperatura = evento
            elif HUMEDAD_MIN_SENSOR <= evento <= HUMEDAD_MAX_SENSOR:
                self._ultima_humedad = evento

    def run(self) -> None:
        """
        Ejecuta el loop de control de riego.

        Evalua condiciones cada INTERVALO_CONTROL_RIEGO segundos
        y riega si se cumplen.
        """
        print("[CONTROL RIEGO] Iniciado")

        while not self._detenido.is_set():
            # Leer valores actuales thread-safe
            with self._lock:
                temp_actual = self._ultima_temperatura
                hum_actual = self._ultima_humedad

            # Evaluar condiciones de riego
            if self._debe_regar(temp_actual, hum_actual):
                self._ejecutar_riego()

            # Esperar intervalo antes de siguiente evaluacion
            time.sleep(INTERVALO_CONTROL_RIEGO)

        print("[CONTROL RIEGO] Detenido")

    def _debe_regar(self, temperatura: float, humedad: float) -> bool:
        """
        Determina si se deben cumplir las condiciones para regar.

        Condiciones:
        - Temperatura entre TEMP_MIN_RIEGO y TEMP_MAX_RIEGO
        - Humedad menor a HUMEDAD_MAX_RIEGO

        Args:
            temperatura: Temperatura actual en grados Celsius.
            humedad: Humedad actual en porcentaje.

        Returns:
            True si se debe regar, False en caso contrario.
        """
        temp_ok = TEMP_MIN_RIEGO <= temperatura <= TEMP_MAX_RIEGO
        hum_ok = humedad < HUMEDAD_MAX_RIEGO
        return temp_ok and hum_ok

    def _ejecutar_riego(self) -> None:
        """
        Ejecuta el riego de la plantacion.

        Intenta regar la plantacion usando el servicio. Maneja excepciones
        si no hay suficiente agua.
        """
        try:
            # Usar fecha actual y valores de sensores
            self._plantacion_service.regar(
                plantacion=self._plantacion,
                fecha=date.today(),
                temperatura=self._ultima_temperatura,
                humedad=self._ultima_humedad
            )
            print(f"[RIEGO] Ejecutado (T={self._ultima_temperatura:.1f}°C, H={self._ultima_humedad:.1f}%)")

        except Exception as e:
            print(f"[RIEGO] Error: {e}")

    def detener(self) -> None:
        """
        Detiene el thread de forma segura.

        Establece el evento de detencion para salir del loop.
        """
        self._detenido.set()

# ================================================================================
# ARCHIVO 3/4: humedad_reader_task.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/humedad_reader_task.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 4/4: temperatura_reader_task.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/riego/temperatura_reader_task.py
# ================================================================================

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

