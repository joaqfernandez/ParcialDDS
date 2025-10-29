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