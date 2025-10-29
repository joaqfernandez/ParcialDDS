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