"""
Servicio base para operaciones con cultivos.

Define la logica comun a todos los servicios de cultivos, incluyendo
absorcion de agua usando el patron Strategy.

Segun US-TECH-004: Los servicios reciben la estrategia de absorcion
via constructor (inyeccion de dependencias) y delegan el calculo.
"""

from abc import ABC
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.patrones.strategy.absorcion_agua_strategy import (
        AbsorcionAguaStrategy
    )


class CultivoService(ABC):
    """
    Servicio base abstracto para operaciones con cultivos.

    Esta clase proporciona funcionalidad comun a todos los servicios de cultivos,
    incluyendo absorcion de agua mediante el patron Strategy. Las subclases
    pueden personalizar el comportamiento mediante herencia.

    Attributes:
        _estrategia_absorcion: Estrategia de absorcion de agua inyectada.
    """

    def __init__(self, estrategia_absorcion: 'AbsorcionAguaStrategy'):
        """
        Inicializa el servicio con una estrategia de absorcion.

        Args:
            estrategia_absorcion: Estrategia para calcular absorcion de agua.
        """
        self._estrategia_absorcion = estrategia_absorcion

    def absorver_agua(
        self,
        cultivo: 'Cultivo',
        fecha: date,
        temperatura: float,
        humedad: float
    ) -> int:
        """
        Calcula y aplica la absorcion de agua del cultivo.

        Este metodo delega el calculo a la estrategia inyectada (patron Strategy),
        luego actualiza el agua del cultivo con la cantidad absorbida.

        Args:
            cultivo: Cultivo que absorbe agua.
            fecha: Fecha actual para calculo seasonal.
            temperatura: Temperatura ambiente en grados Celsius.
            humedad: Humedad ambiente en porcentaje.

        Returns:
            Cantidad de agua absorbida en litros.
        """
        # Delegar calculo a la estrategia (patron Strategy)
        agua_absorbida = self._estrategia_absorcion.calcular_absorcion(
            fecha=fecha,
            temperatura=temperatura,
            humedad=humedad,
            cultivo=cultivo
        )

        # Actualizar agua del cultivo
        agua_actual = cultivo.get_agua()
        cultivo.set_agua(agua_actual + agua_absorbida)

        return agua_absorbida

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """
        Muestra los datos basicos del cultivo en consola.

        Las subclases pueden sobrescribir este metodo para agregar
        informacion especifica del tipo de cultivo.

        Args:
            cultivo: Cultivo a mostrar.
        """
        print(f"  Agua: {cultivo.get_agua()}L")
        print(f"  Superficie: {cultivo.get_superficie()}m²")