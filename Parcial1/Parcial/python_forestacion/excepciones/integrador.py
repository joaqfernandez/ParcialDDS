"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 5
"""

# ================================================================================
# ARCHIVO 1/5: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/__init__.py
# ================================================================================

"""
Paquete de excepciones del sistema de gestion forestal.

Este paquete contiene la jerarquia de excepciones personalizadas del dominio,
con mensajes descriptivos para usuarios finales y personal tecnico.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.superficie_insuficiente_exception import (
    SuperficieInsuficienteException
)
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException

__all__ = [
    "ForestacionException",
    "SuperficieInsuficienteException",
    "AguaAgotadaException",
    "PersistenciaException",
]

# ================================================================================
# ARCHIVO 2/5: agua_agotada_exception.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/agua_agotada_exception.py
# ================================================================================

"""
Excepcion para casos de agua agotada en plantaciones.

Se lanza cuando se intenta regar cultivos pero no hay suficiente agua
disponible en la plantacion.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class AguaAgotadaException(ForestacionException):
    """
    Excepcion lanzada cuando no hay suficiente agua para regar.

    Esta excepcion se utiliza cuando se intenta realizar operaciones de riego
    pero la cantidad de agua disponible es insuficiente.

    Attributes:
        _agua_disponible: Cantidad de agua disponible en litros.
        _agua_requerida: Cantidad de agua necesaria en litros.
    """

    def __init__(self, agua_disponible: int, agua_requerida: int = 0):
        """
        Inicializa la excepcion con datos de agua.

        Args:
            agua_disponible: Litros de agua disponibles en plantacion.
            agua_requerida: Litros de agua necesarios para la operacion.
        """
        if agua_requerida > 0:
            user_message = (
                f"Agua insuficiente para regar. "
                f"Se requieren {agua_requerida}L pero solo hay {agua_disponible}L disponibles."
            )
        else:
            user_message = (
                f"El agua de la plantacion esta agotada ({agua_disponible}L). "
                f"No se pueden realizar operaciones de riego."
            )

        technical_message = (
            f"AguaAgotadaException: "
            f"Disponible={agua_disponible}L, "
            f"Requerida={agua_requerida}L"
        )
        super().__init__(user_message, technical_message)
        self._agua_disponible = agua_disponible
        self._agua_requerida = agua_requerida

    def get_agua_disponible(self) -> int:
        """
        Obtiene la cantidad de agua disponible.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua_disponible

    def get_agua_requerida(self) -> int:
        """
        Obtiene la cantidad de agua requerida.

        Returns:
            Litros de agua necesarios.
        """
        return self._agua_requerida

# ================================================================================
# ARCHIVO 3/5: forestacion_exception.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/forestacion_exception.py
# ================================================================================

"""
Excepcion base del sistema de gestion forestal.

Este modulo define la excepcion base de la cual heredan todas las excepciones
especificas del dominio forestal.
"""


class ForestacionException(Exception):
    """
    Excepcion base para todas las excepciones del sistema de forestacion.

    Esta clase proporciona funcionalidad comun para todas las excepciones del dominio,
    incluyendo mensajes separados para usuarios finales y personal tecnico.

    Attributes:
        _user_message: Mensaje amigable para mostrar al usuario final.
        _technical_message: Mensaje tecnico detallado para logs y debugging.
    """

    def __init__(self, user_message: str, technical_message: str = ""):
        """
        Inicializa la excepcion con mensajes para usuario y tecnico.

        Args:
            user_message: Mensaje amigable para el usuario final.
            technical_message: Mensaje tecnico detallado (opcional).
        """
        super().__init__(user_message)
        self._user_message = user_message
        self._technical_message = technical_message if technical_message else user_message

    def get_user_message(self) -> str:
        """
        Obtiene el mensaje amigable para el usuario.

        Returns:
            Mensaje de error para mostrar al usuario final.
        """
        return self._user_message

    def get_technical_message(self) -> str:
        """
        Obtiene el mensaje tecnico detallado.

        Returns:
            Mensaje tecnico para logs y debugging.
        """
        return self._technical_message

    def get_full_message(self) -> str:
        """
        Obtiene ambos mensajes combinados.

        Returns:
            Mensaje completo con informacion de usuario y tecnica.
        """
        if self._user_message == self._technical_message:
            return self._user_message
        return f"{self._user_message}\nDetalle tecnico: {self._technical_message}"

# ================================================================================
# ARCHIVO 4/5: persistencia_exception.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/persistencia_exception.py
# ================================================================================

"""
Excepcion para errores de persistencia de datos.

Se lanza cuando ocurren problemas al guardar o cargar datos del sistema
de archivos.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class PersistenciaException(ForestacionException):
    """
    Excepcion lanzada cuando falla la persistencia de datos.

    Esta excepcion se utiliza para errores relacionados con operaciones
    de entrada/salida de archivos, como serialization con Pickle.

    Attributes:
        _archivo: Ruta del archivo donde ocurrio el error.
        _operacion: Tipo de operacion que fallo (guardar/cargar).
    """

    def __init__(self, archivo: str, operacion: str, detalle: str = ""):
        """
        Inicializa la excepcion con detalles de la operacion fallida.

        Args:
            archivo: Ruta del archivo involucrado.
            operacion: Tipo de operacion (ej: 'guardar', 'cargar').
            detalle: Informacion adicional sobre el error (opcional).
        """
        user_message = (
            f"Error al {operacion} datos en el archivo '{archivo}'. "
            f"Verifique permisos y espacio en disco."
        )
        technical_message = (
            f"PersistenciaException: "
            f"Operacion='{operacion}', Archivo='{archivo}'"
        )
        if detalle:
            technical_message += f", Detalle: {detalle}"

        super().__init__(user_message, technical_message)
        self._archivo = archivo
        self._operacion = operacion

    def get_archivo(self) -> str:
        """
        Obtiene la ruta del archivo donde ocurrio el error.

        Returns:
            Ruta del archivo.
        """
        return self._archivo

    def get_operacion(self) -> str:
        """
        Obtiene el tipo de operacion que fallo.

        Returns:
            Nombre de la operacion (guardar/cargar).
        """
        return self._operacion

# ================================================================================
# ARCHIVO 5/5: superficie_insuficiente_exception.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/excepciones/superficie_insuficiente_exception.py
# ================================================================================

"""
Excepcion para casos de superficie insuficiente en plantaciones.

Se lanza cuando se intenta plantar cultivos pero no hay suficiente superficie
disponible en la plantacion.
"""

from python_forestacion.excepciones.forestacion_exception import ForestacionException


class SuperficieInsuficienteException(ForestacionException):
    """
    Excepcion lanzada cuando no hay suficiente superficie para plantar.

    Esta excepcion se utiliza cuando la superficie requerida para plantar
    cultivos excede la superficie disponible en la plantacion.

    Attributes:
        _superficie_requerida: Superficie total necesaria en metros cuadrados.
        _superficie_disponible: Superficie disponible en la plantacion.
    """

    def __init__(
        self,
        superficie_requerida: float,
        superficie_disponible: float
    ):
        """
        Inicializa la excepcion con datos de superficie.

        Args:
            superficie_requerida: Metros cuadrados necesarios para plantar.
            superficie_disponible: Metros cuadrados disponibles en plantacion.
        """
        user_message = (
            f"No hay suficiente superficie disponible para plantar. "
            f"Se requieren {superficie_requerida:.2f}m² pero solo hay "
            f"{superficie_disponible:.2f}m² disponibles."
        )
        technical_message = (
            f"SuperficieInsuficienteException: "
            f"Requerida={superficie_requerida}, "
            f"Disponible={superficie_disponible}, "
            f"Deficit={superficie_requerida - superficie_disponible}"
        )
        super().__init__(user_message, technical_message)
        self._superficie_requerida = superficie_requerida
        self._superficie_disponible = superficie_disponible

    def get_superficie_requerida(self) -> float:
        """
        Obtiene la superficie requerida.

        Returns:
            Superficie necesaria en metros cuadrados.
        """
        return self._superficie_requerida

    def get_superficie_disponible(self) -> float:
        """
        Obtiene la superficie disponible.

        Returns:
            Superficie disponible en metros cuadrados.
        """
        return self._superficie_disponible

    def get_deficit_superficie(self) -> float:
        """
        Calcula el deficit de superficie.

        Returns:
            Diferencia entre superficie requerida y disponible.
        """
        return self._superficie_requerida - self._superficie_disponible

