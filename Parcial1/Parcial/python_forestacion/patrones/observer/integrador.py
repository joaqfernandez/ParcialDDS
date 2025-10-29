"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/observer
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/observer/__init__.py
# ================================================================================

"""Paquete del patron Observer."""

from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.patrones.observer.observable import Observable

__all__ = [
    "Observer",
    "Observable",
]

# ================================================================================
# ARCHIVO 2/3: observable.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/observer/observable.py
# ================================================================================

"""
Clase Observable para el patron Observer.

Permite que objetos se suscriban para recibir notificaciones de eventos.

Segun US-TECH-003: Usa Generics (TypeVar) para tipo-seguridad y
thread-safety en notificaciones.
"""

import threading
from typing import TypeVar, Generic, List
from python_forestacion.patrones.observer.observer import Observer

T = TypeVar('T')


class Observable(Generic[T]):
    """
    Clase base para objetos observables genericos.

    Los observables mantienen una lista de observadores y los notifican
    cuando ocurre un evento. El tipo generico T define el tipo de evento.

    Type Parameters:
        T: Tipo de evento que se notifica a los observadores.

    Attributes:
        _observadores: Lista de observadores suscritos.
        _lock: Lock para thread-safety en notificaciones.

    Examples:
        >>> class Sensor(Observable[float]):
        ...     def leer_temperatura(self) -> float:
        ...         temp = 25.5
        ...         self.notificar_observadores(temp)
        ...         return temp
    """

    def __init__(self):
        """
        Inicializa el observable con lista vacia de observadores.
        """
        self._observadores: List[Observer[T]] = []
        self._lock = threading.Lock()

    def agregar_observador(self, observador: Observer[T]) -> None:
        """
        Agrega un observador a la lista de suscritos.

        Thread-safe: Usa lock para evitar condiciones de carrera.

        Args:
            observador: Observador a agregar.
        """
        with self._lock:
            if observador not in self._observadores:
                self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """
        Elimina un observador de la lista de suscritos.

        Thread-safe: Usa lock para evitar condiciones de carrera.

        Args:
            observador: Observador a eliminar.
        """
        with self._lock:
            if observador in self._observadores:
                self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """
        Notifica a todos los observadores suscritos con un evento.

        Thread-safe: Crea una copia de la lista antes de iterar para
        evitar problemas si se modifica durante la iteracion.

        Args:
            evento: Evento a notificar (tipo T).
        """
        # Crear copia para thread-safety
        with self._lock:
            observadores_copia = self._observadores.copy()

        # Notificar sin mantener el lock (permite modificaciones concurrentes)
        for observador in observadores_copia:
            observador.actualizar(evento)

    def obtener_cantidad_observadores(self) -> int:
        """
        Obtiene la cantidad de observadores suscritos.

        Returns:
            Numero de observadores.
        """
        with self._lock:
            return len(self._observadores)

# ================================================================================
# ARCHIVO 3/3: observer.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/patrones/observer/observer.py
# ================================================================================

"""
Interfaz Observer para el patron Observer.

Define el contrato que deben cumplir todos los observadores que deseen
recibir notificaciones de eventos.

Segun US-TECH-003: Usa Generics (TypeVar) para tipo-seguridad.
"""

from abc import ABC, abstractmethod
from typing import TypeVar, Generic

T = TypeVar('T')


class Observer(Generic[T], ABC):
    """
    Interfaz abstracta para observadores genericos.

    Los observadores reciben notificaciones cuando el estado del observable
    cambia. El tipo generico T define el tipo de evento que se notifica.

    Type Parameters:
        T: Tipo de evento que el observador puede recibir.

    Examples:
        >>> class TemperaturaObserver(Observer[float]):
        ...     def actualizar(self, evento: float) -> None:
        ...         print(f"Nueva temperatura: {evento}°C")
    """

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Metodo llamado cuando el observable notifica un cambio.

        Args:
            evento: Evento notificado por el observable (tipo T).
        """
        pass

