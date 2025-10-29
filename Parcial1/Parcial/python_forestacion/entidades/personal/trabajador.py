"""
Entidad Trabajador - Persona que realiza tareas en la plantacion.

Segun US-014 y US-015: Trabajador tiene DNI, nombre, apto medico (opcional)
y lista de tareas asignadas.
"""

from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.apto_medico import AptoMedico
    from python_forestacion.entidades.personal.tarea import Tarea


class Trabajador:
    """
    Entidad que representa un trabajador agricola.

    Los trabajadores tienen DNI, nombre, apto medico (obligatorio para trabajar)
    y una lista de tareas asignadas.

    Attributes:
        _dni: Documento Nacional de Identidad del trabajador.
        _nombre: Nombre completo del trabajador.
        _apto_medico: Certificado de aptitud medica (opcional).
        _tareas: Lista de tareas asignadas al trabajador.
    """

    def __init__(
        self,
        dni: int,
        nombre: str,
        tareas: List['Tarea'] = None,
        apto_medico: Optional['AptoMedico'] = None
    ):
        """
        Inicializa un Trabajador con sus datos.

        Args:
            dni: Documento Nacional de Identidad.
            nombre: Nombre completo del trabajador.
            tareas: Lista inicial de tareas (opcional).
            apto_medico: Certificado medico (opcional).

        Raises:
            ValueError: Si DNI es negativo.
        """
        if dni < 0:
            raise ValueError("El DNI debe ser un numero positivo")

        self._dni = dni
        self._nombre = nombre
        self._apto_medico = apto_medico
        self._tareas: List['Tarea'] = tareas if tareas is not None else []

    def get_dni(self) -> int:
        """
        Obtiene el DNI del trabajador.

        Returns:
            Documento Nacional de Identidad.
        """
        return self._dni

    def set_dni(self, dni: int) -> None:
        """
        Establece el DNI del trabajador.

        Args:
            dni: Nuevo DNI.

        Raises:
            ValueError: Si DNI es negativo.
        """
        if dni < 0:
            raise ValueError("El DNI debe ser un numero positivo")
        self._dni = dni

    def get_nombre(self) -> str:
        """
        Obtiene el nombre del trabajador.

        Returns:
            Nombre completo.
        """
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """
        Establece el nombre del trabajador.

        Args:
            nombre: Nuevo nombre.
        """
        self._nombre = nombre

    def get_apto_medico(self) -> Optional['AptoMedico']:
        """
        Obtiene el apto medico del trabajador.

        Returns:
            Certificado medico o None si no tiene.
        """
        return self._apto_medico

    def set_apto_medico(self, apto_medico: Optional['AptoMedico']) -> None:
        """
        Establece el apto medico del trabajador.

        Args:
            apto_medico: Nuevo certificado medico o None.
        """
        self._apto_medico = apto_medico

    def tiene_apto_medico(self) -> bool:
        """
        Verifica si el trabajador tiene apto medico vigente.

        Returns:
            True si tiene apto medico, False en caso contrario.
        """
        return self._apto_medico is not None

    def get_tareas(self) -> List['Tarea']:
        """
        Obtiene la lista de tareas asignadas.

        Returns:
            Lista de tareas del trabajador.
        """
        return self._tareas

    def agregar_tarea(self, tarea: 'Tarea') -> None:
        """
        Agrega una tarea a la lista del trabajador.

        Args:
            tarea: Tarea a asignar.
        """
        self._tareas.append(tarea)

    def tiene_tareas_pendientes(self) -> bool:
        """
        Verifica si el trabajador tiene tareas pendientes.

        Returns:
            True si tiene al menos una tarea pendiente, False en caso contrario.
        """
        return any(tarea.esta_pendiente() for tarea in self._tareas)

    def obtener_tareas_pendientes(self) -> List['Tarea']:
        """
        Obtiene solo las tareas que estan pendientes.

        Returns:
            Lista de tareas pendientes.
        """
        return [tarea for tarea in self._tareas if tarea.esta_pendiente()]

    def obtener_tareas_ordenadas_por_id(self, descendente: bool = True) -> List['Tarea']:
        """
        Obtiene las tareas ordenadas por ID.

        Args:
            descendente: True para orden descendente, False para ascendente.

        Returns:
            Lista de tareas ordenadas por ID.
        """
        return sorted(self._tareas, key=lambda t: t.get_id_tarea(), reverse=descendente)