"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/__init__.py
# ================================================================================

"""Paquete de entidades de personal."""

from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.herramienta import Herramienta
from python_forestacion.entidades.personal.tarea import Tarea
from python_forestacion.entidades.personal.trabajador import Trabajador

__all__ = [
    "AptoMedico",
    "Herramienta",
    "Tarea",
    "Trabajador",
]

# ================================================================================
# ARCHIVO 2/5: apto_medico.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/apto_medico.py
# ================================================================================

"""
Entidad AptoMedico - Certificacion medica requerida para trabajadores.

Segun US-014: AptoMedico tiene fecha de emision y observaciones medicas.
"""

from datetime import date


class AptoMedico:
    """
    Entidad que representa un certificado de aptitud medica.

    El apto medico es obligatorio para que un trabajador pueda realizar
    tareas en la plantacion.

    Attributes:
        _fecha_emision: Fecha en que se emitio el certificado medico.
        _observaciones: Observaciones o restricciones medicas.
    """

    def __init__(self, fecha_emision: date, observaciones: str = ""):
        """
        Inicializa un AptoMedico con fecha y observaciones.

        Args:
            fecha_emision: Fecha de emision del certificado.
            observaciones: Observaciones medicas (opcional).
        """
        self._fecha_emision = fecha_emision
        self._observaciones = observaciones

    def get_fecha_emision(self) -> date:
        """
        Obtiene la fecha de emision del apto medico.

        Returns:
            Fecha de emision.
        """
        return self._fecha_emision

    def set_fecha_emision(self, fecha_emision: date) -> None:
        """
        Establece la fecha de emision del apto medico.

        Args:
            fecha_emision: Nueva fecha de emision.
        """
        self._fecha_emision = fecha_emision

    def get_observaciones(self) -> str:
        """
        Obtiene las observaciones medicas.

        Returns:
            Observaciones del certificado medico.
        """
        return self._observaciones

    def set_observaciones(self, observaciones: str) -> None:
        """
        Establece las observaciones medicas.

        Args:
            observaciones: Nuevas observaciones.
        """
        self._observaciones = observaciones

# ================================================================================
# ARCHIVO 3/5: herramienta.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/herramienta.py
# ================================================================================

"""
Entidad Herramienta - Equipamiento certificado para tareas agricolas.

Segun US-016: Herramienta tiene ID, nombre y certificacion de seguridad.
"""


class Herramienta:
    """
    Entidad que representa una herramienta de trabajo.

    Las herramientas tienen identificador unico, nombre y certificacion
    de higiene y seguridad requerida para uso en plantaciones.

    Attributes:
        _id_herramienta: Identificador unico de la herramienta.
        _nombre: Nombre de la herramienta.
        _certificacion_seguridad: Certificacion de higiene y seguridad.
    """

    def __init__(
        self,
        id_herramienta: int,
        nombre: str,
        certificacion_seguridad: str
    ):
        """
        Inicializa una Herramienta con sus datos.

        Args:
            id_herramienta: Identificador unico.
            nombre: Nombre de la herramienta.
            certificacion_seguridad: Certificacion H&S.

        Raises:
            ValueError: Si id_herramienta es negativo.
        """
        if id_herramienta < 0:
            raise ValueError("El ID de herramienta debe ser un numero positivo")

        self._id_herramienta = id_herramienta
        self._nombre = nombre
        self._certificacion_seguridad = certificacion_seguridad

    def get_id_herramienta(self) -> int:
        """
        Obtiene el ID de la herramienta.

        Returns:
            Identificador de la herramienta.
        """
        return self._id_herramienta

    def set_id_herramienta(self, id_herramienta: int) -> None:
        """
        Establece el ID de la herramienta.

        Args:
            id_herramienta: Nuevo ID.

        Raises:
            ValueError: Si id_herramienta es negativo.
        """
        if id_herramienta < 0:
            raise ValueError("El ID de herramienta debe ser un numero positivo")
        self._id_herramienta = id_herramienta

    def get_nombre(self) -> str:
        """
        Obtiene el nombre de la herramienta.

        Returns:
            Nombre de la herramienta.
        """
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        """
        Establece el nombre de la herramienta.

        Args:
            nombre: Nuevo nombre.
        """
        self._nombre = nombre

    def get_certificacion_seguridad(self) -> str:
        """
        Obtiene la certificacion de seguridad.

        Returns:
            Certificacion de higiene y seguridad.
        """
        return self._certificacion_seguridad

    def set_certificacion_seguridad(self, certificacion: str) -> None:
        """
        Establece la certificacion de seguridad.

        Args:
            certificacion: Nueva certificacion H&S.
        """
        self._certificacion_seguridad = certificacion   

# ================================================================================
# ARCHIVO 4/5: tarea.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/tarea.py
# ================================================================================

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

# ================================================================================
# ARCHIVO 5/5: trabajador.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/personal/trabajador.py
# ================================================================================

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

