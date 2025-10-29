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