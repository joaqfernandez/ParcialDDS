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