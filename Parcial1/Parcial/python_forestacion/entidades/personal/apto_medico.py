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