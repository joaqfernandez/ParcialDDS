"""
Clase generica Paquete para empaquetado tipado de cultivos.

Segun US-019: Permite cosechar y empaquetar cultivos de forma tipo-segura
usando Generics.
"""

from typing import TypeVar, Generic, List

T = TypeVar('T')


class Paquete(Generic[T]):
    """
    Contenedor generico para empaquetar items de un tipo especifico.

    Usa Generics para garantizar tipo-seguridad en tiempo de compilacion.
    Util para empaquetar cultivos cosechados del mismo tipo.

    Type Parameters:
        T: Tipo de items que contiene el paquete.

    Attributes:
        _items: Lista de items empaquetados.

    Examples:
        >>> paquete_pinos = Paquete[Pino]()
        >>> paquete_pinos.agregar(pino1)
        >>> paquete_pinos.agregar(pino2)
        >>> print(paquete_pinos.obtener_cantidad())
        2
    """

    def __init__(self):
        """
        Inicializa un paquete vacio.
        """
        self._items: List[T] = []

    def agregar(self, item: T) -> None:
        """
        Agrega un item al paquete.

        Args:
            item: Item a agregar (tipo T).
        """
        self._items.append(item)

    def obtener_items(self) -> List[T]:
        """
        Obtiene todos los items del paquete.

        Returns:
            Lista de items empaquetados.
        """
        return self._items

    def obtener_cantidad(self) -> int:
        """
        Obtiene la cantidad de items en el paquete.

        Returns:
            Numero de items.
        """
        return len(self._items)

    def esta_vacio(self) -> bool:
        """
        Verifica si el paquete esta vacio.

        Returns:
            True si no tiene items, False en caso contrario.
        """
        return len(self._items) == 0