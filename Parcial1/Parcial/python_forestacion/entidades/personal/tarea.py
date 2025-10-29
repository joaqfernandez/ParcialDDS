"""
Entidad Tarea - Representa una tarea asignada a un trabajador.

Segun US-015: Tarea tiene ID, fecha programada, estado, descripcion
y posible herramienta asociada.
"""

from datetime import date
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.herramienta import Herramienta


class Tarea:
    """
    Entidad que representa una tarea asignada a un trabajador.

    Las tareas tienen fecha programada, estado (pendiente/completada),
    descripcion y opcionalmente una herramienta requerida.

    Attributes:
        _id_tarea: Identificador unico de la tarea.
        _fecha_programada: Fecha en que debe ejecutarse la tarea.
        _estado: Estado de la tarea (pendiente/completada).
        _descripcion: Descripcion de la tarea a realizar.
        _herramienta: Herramienta requerida para la tarea (opcional).
    """

    def __init__(
        self,
        id_tarea: int,
        fecha_programada: date,
        descripcion: str,
        herramienta: Optional['Herramienta'] = None
    ):
        """
        Inicializa una Tarea con sus datos.

        Args:
            id_tarea: Identificador unico de la tarea.
            fecha_programada: Fecha programada para ejecutar la tarea.
            descripcion: Descripcion de la tarea.
            herramienta: Herramienta requerida (opcional).

        Raises:
            ValueError: Si id_tarea es negativo.
        """
        if id_tarea < 0:
            raise ValueError("El ID de tarea debe ser un numero positivo")

        self._id_tarea = id_tarea
        self._fecha_programada = fecha_programada
        self._estado = "pendiente"
        self._descripcion = descripcion
        self._herramienta = herramienta

    def get_id_tarea(self) -> int:
        """
        Obtiene el ID de la tarea.

        Returns:
            Identificador de la tarea.
        """
        return self._id_tarea

    def set_id_tarea(self, id_tarea: int) -> None:
        """
        Establece el ID de la tarea.

        Args:
            id_tarea: Nuevo ID de tarea.

        Raises:
            ValueError: Si id_tarea es negativo.
        """
        if id_tarea < 0:
            raise ValueError("El ID de tarea debe ser un numero positivo")
        self._id_tarea = id_tarea

    def get_fecha_programada(self) -> date:
        """
        Obtiene la fecha programada de la tarea.

        Returns:
            Fecha programada.
        """
        return self._fecha_programada

    def set_fecha_programada(self, fecha_programada: date) -> None:
        """
        Establece la fecha programada de la tarea.

        Args:
            fecha_programada: Nueva fecha programada.
        """
        self._fecha_programada = fecha_programada

    def get_estado(self) -> str:
        """
        Obtiene el estado de la tarea.

        Returns:
            Estado actual (pendiente/completada).
        """
        return self._estado

    def set_estado(self, estado: str) -> None:
        """
        Establece el estado de la tarea.

        Args:
            estado: Nuevo estado (pendiente/completada).
        """
        self._estado = estado

    def get_descripcion(self) -> str:
        """
        Obtiene la descripcion de la tarea.

        Returns:
            Descripcion de la tarea.
        """
        return self._descripcion

    def set_descripcion(self, descripcion: str) -> None:
        """
        Establece la descripcion de la tarea.

        Args:
            descripcion: Nueva descripcion.
        """
        self._descripcion = descripcion

    def get_herramienta(self) -> Optional['Herramienta']:
        """
        Obtiene la herramienta requerida para la tarea.

        Returns:
            Herramienta requerida o None si no requiere.
        """
        return self._herramienta

    def set_herramienta(self, herramienta: Optional['Herramienta']) -> None:
        """
        Establece la herramienta requerida para la tarea.

        Args:
            herramienta: Herramienta a asignar o None.
        """
        self._herramienta = herramienta

    def marcar_completada(self) -> None:
        """
        Marca la tarea como completada.

        Cambia el estado de la tarea a 'completada'.
        """
        self._estado = "completada"

    def esta_pendiente(self) -> bool:
        """
        Verifica si la tarea esta pendiente.

        Returns:
            True si esta pendiente, False si esta completada.
        """
        return self._estado == "pendiente"