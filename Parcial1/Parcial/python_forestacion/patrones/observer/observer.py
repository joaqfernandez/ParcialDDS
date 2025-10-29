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