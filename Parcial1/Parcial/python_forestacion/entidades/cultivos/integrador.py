"""
Archivo integrador generado automaticamente
Directorio: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos
Fecha: 2025-10-28 22:33:55
Total de archivos integrados: 9
"""

# ================================================================================
# ARCHIVO 1/9: __init__.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/__init__.py
# ================================================================================

"""Paquete de entidades de cultivos."""

from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

__all__ = [
    "Cultivo",
    "Arbol",
    "Hortaliza",
    "Pino",
    "Olivo",
    "TipoAceituna",
    "Lechuga",
    "Zanahoria",
]

# ================================================================================
# ARCHIVO 2/9: arbol.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/arbol.py
# ================================================================================

"""
Clase base para cultivos de tipo arbol.

Los arboles tienen caracteristicas especificas como altura y crecimiento
a lo largo del tiempo.
"""

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo):
    """
    Clase base para arboles (Pino, Olivo).

    Los arboles se caracterizan por tener altura y capacidad de crecimiento.

    Attributes:
        _altura: Altura del arbol en metros.
    """

    def __init__(self, agua: int, superficie: float, altura: float):
        """
        Inicializa un arbol con agua, superficie y altura.

        Args:
            agua: Litros de agua iniciales.
            superficie: Metros cuadrados que ocupa.
            altura: Altura inicial en metros.

        Raises:
            ValueError: Si altura es negativa o cero.
        """
        super().__init__(agua, superficie)
        if altura <= 0:
            raise ValueError("La altura debe ser mayor a 0")
        self._altura = altura

    def get_altura(self) -> float:
        """
        Obtiene la altura del arbol.

        Returns:
            Altura en metros.
        """
        return self._altura

    def set_altura(self, altura: float) -> None:
        """
        Establece la altura del arbol.

        Args:
            altura: Nueva altura en metros.

        Raises:
            ValueError: Si altura es negativa o cero.
        """
        if altura <= 0:
            raise ValueError("La altura debe ser mayor a 0")
        self._altura = altura

# ================================================================================
# ARCHIVO 3/9: cultivo.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/cultivo.py
# ================================================================================

"""
Clase base abstracta para todos los cultivos del sistema.

Define la estructura comun que comparten todos los tipos de cultivos
(arboles y hortalizas).
"""

from abc import ABC


class Cultivo(ABC):
    """
    Clase base abstracta para cultivos.

    Esta clase define los atributos comunes a todos los cultivos del sistema,
    incluyendo arboles (Pino, Olivo) y hortalizas (Lechuga, Zanahoria).

    Attributes:
        _agua: Cantidad de agua en litros disponible en el cultivo.
        _superficie: Superficie en metros cuadrados que ocupa el cultivo.
    """

    def __init__(self, agua: int, superficie: float):
        """
        Inicializa un cultivo con agua y superficie.

        Args:
            agua: Litros de agua iniciales del cultivo.
            superficie: Metros cuadrados que ocupa el cultivo.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
            ValueError: Si agua es negativa.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")

        self._agua = agua
        self._superficie = superficie

    def get_agua(self) -> int:
        """
        Obtiene la cantidad de agua del cultivo.

        Returns:
            Litros de agua disponibles.
        """
        return self._agua

    def set_agua(self, agua: int) -> None:
        """
        Establece la cantidad de agua del cultivo.

        Args:
            agua: Nueva cantidad de agua en litros.

        Raises:
            ValueError: Si agua es negativa.
        """
        if agua < 0:
            raise ValueError("El agua no puede ser negativa")
        self._agua = agua

    def get_superficie(self) -> float:
        """
        Obtiene la superficie que ocupa el cultivo.

        Returns:
            Superficie en metros cuadrados.
        """
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie del cultivo.

        Args:
            superficie: Nueva superficie en metros cuadrados.

        Raises:
            ValueError: Si superficie es menor o igual a 0.
        """
        if superficie <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        self._superficie = superficie

# ================================================================================
# ARCHIVO 4/9: hortaliza.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/hortaliza.py
# ================================================================================

"""
Clase base para cultivos de tipo hortaliza.

Las hortalizas son cultivos de ciclo corto que pueden cultivarse en invernadero.
"""

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo):
    """
    Clase base para hortalizas (Lechuga, Zanahoria).

    Las hortalizas se caracterizan por ser cultivos de ciclo corto y
    pueden requerir condiciones de invernadero.

    Attributes:
        _invernadero: Indica si la hortaliza esta en invernadero.
    """

    def __init__(self, agua: int, superficie: float, invernadero: bool):
        """
        Inicializa una hortaliza con agua, superficie e invernadero.

        Args:
            agua: Litros de agua iniciales.
            superficie: Metros cuadrados que ocupa.
            invernadero: True si esta en invernadero, False en caso contrario.
        """
        super().__init__(agua, superficie)
        self._invernadero = invernadero

    def get_invernadero(self) -> bool:
        """
        Obtiene si la hortaliza esta en invernadero.

        Returns:
            True si esta en invernadero, False en caso contrario.
        """
        return self._invernadero

    def set_invernadero(self, invernadero: bool) -> None:
        """
        Establece si la hortaliza esta en invernadero.

        Args:
            invernadero: True para invernadero, False para exterior.
        """
        self._invernadero = invernadero

# ================================================================================
# ARCHIVO 5/9: lechuga.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/lechuga.py
# ================================================================================

"""
Entidad Lechuga - Hortaliza de invernadero con variedad.

Segun US-006: Lechuga es una hortaliza con variedad, superficie de 0.15m²,
agua inicial de 1L y cultivada en invernadero.
"""

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    AGUA_INICIAL_LECHUGA,
    SUPERFICIE_LECHUGA
)


class Lechuga(Hortaliza):
    """
    Entidad que representa un cultivo de Lechuga.

    La lechuga es una hortaliza de ciclo corto cultivada en invernadero.

    Attributes:
        _variedad: Variedad de la lechuga (ej: Criolla, Romana, Iceberg).
    """

    def __init__(self, variedad: str):
        """
        Inicializa una Lechuga con su variedad.

        Args:
            variedad: Nombre de la variedad de lechuga.
        """
        super().__init__(
            agua=AGUA_INICIAL_LECHUGA,
            superficie=SUPERFICIE_LECHUGA,
            invernadero=True
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """
        Obtiene la variedad de la lechuga.

        Returns:
            Nombre de la variedad.
        """
        return self._variedad

    def set_variedad(self, variedad: str) -> None:
        """
        Establece la variedad de la lechuga.

        Args:
            variedad: Nueva variedad de lechuga.
        """
        self._variedad = variedad
        

# ================================================================================
# ARCHIVO 6/9: olivo.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/olivo.py
# ================================================================================

"""
Entidad Olivo - Arbol frutal con tipo de aceituna.

Segun US-005: Olivo es un arbol con tipo de aceituna (Arbequina, Picual, Manzanilla),
superficie de 3.0m², agua inicial de 5L y altura inicial de 0.5m.
"""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.constantes import (
    AGUA_INICIAL_OLIVO,
    SUPERFICIE_OLIVO,
    ALTURA_INICIAL_OLIVO
)


class Olivo(Arbol):
    """
    Entidad que representa un cultivo de Olivo.

    El olivo es un arbol frutal que produce aceitunas de diferentes tipos.

    Attributes:
        _tipo_aceituna: Tipo de aceituna que produce el olivo.
    """

    def __init__(self, tipo_aceituna: TipoAceituna):
        """
        Inicializa un Olivo con su tipo de aceituna.

        Args:
            tipo_aceituna: Tipo de aceituna (enum TipoAceituna).
        """
        super().__init__(
            agua=AGUA_INICIAL_OLIVO,
            superficie=SUPERFICIE_OLIVO,
            altura=ALTURA_INICIAL_OLIVO
        )
        self._tipo_aceituna = tipo_aceituna

    def get_tipo_aceituna(self) -> TipoAceituna:
        """
        Obtiene el tipo de aceituna del olivo.

        Returns:
            Tipo de aceituna (enum).
        """
        return self._tipo_aceituna

    def set_tipo_aceituna(self, tipo_aceituna: TipoAceituna) -> None:
        """
        Establece el tipo de aceituna del olivo.

        Args:
            tipo_aceituna: Nuevo tipo de aceituna.
        """
        self._tipo_aceituna = tipo_aceituna

# ================================================================================
# ARCHIVO 7/9: pino.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/pino.py
# ================================================================================

"""
Entidad Pino - Arbol de madera con variedad configurable.

Segun US-004: Pino es un arbol con variedad (Parana, Elliott, Taeda),
superficie de 2.0m², agua inicial de 2L y altura inicial de 1.0m.
"""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.constantes import (
    AGUA_INICIAL_PINO,
    SUPERFICIE_PINO,
    ALTURA_INICIAL_PINO
)


class Pino(Arbol):
    """
    Entidad que representa un cultivo de Pino.

    El pino es un arbol maderable con diferentes variedades disponibles
    (Parana, Elliott, Taeda, etc.).

    Attributes:
        _variedad: Variedad del pino (ej: Parana, Elliott, Taeda).
    """

    def __init__(self, variedad: str):
        """
        Inicializa un Pino con su variedad.

        Args:
            variedad: Nombre de la variedad del pino.
        """
        super().__init__(
            agua=AGUA_INICIAL_PINO,
            superficie=SUPERFICIE_PINO,
            altura=ALTURA_INICIAL_PINO
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        """
        Obtiene la variedad del pino.

        Returns:
            Nombre de la variedad.
        """
        return self._variedad

    def set_variedad(self, variedad: str) -> None:
        """
        Establece la variedad del pino.

        Args:
            variedad: Nueva variedad del pino.
        """
        self._variedad = variedad

# ================================================================================
# ARCHIVO 8/9: tipo_aceituna.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/tipo_aceituna.py
# ================================================================================

"""
Enumeracion de tipos de aceituna disponibles para olivos.

Segun US-005: Los tipos disponibles son Arbequina, Picual y Manzanilla.
"""

from enum import Enum


class TipoAceituna(Enum):
    """
    Tipos de aceituna que pueden producir los olivos.

    Attributes:
        ARBEQUINA: Variedad de aceituna Arbequina.
        PICUAL: Variedad de aceituna Picual.
        MANZANILLA: Variedad de aceituna Manzanilla.
    """

    ARBEQUINA = "Arbequina"
    PICUAL = "Picual"
    MANZANILLA = "Manzanilla"

# ================================================================================
# ARCHIVO 9/9: zanahoria.py
# Ruta: /Users/joaquinfernandez/Documents/Facultad/Diseño de sistemas/Parcial1/Parcial/python_forestacion/entidades/cultivos/zanahoria.py
# ================================================================================

"""
Entidad Zanahoria - Hortaliza con opcion baby carrot.

Segun US-007: Zanahoria es una hortaliza con opcion baby_carrot (boolean),
superficie de 0.1m² y agua inicial de 1L.
"""

from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA
)


class Zanahoria(Hortaliza):
    """
    Entidad que representa un cultivo de Zanahoria.

    La zanahoria es una hortaliza de raiz que puede ser baby carrot.

    Attributes:
        _baby_carrot: Indica si es una zanahoria tipo baby carrot.
    """

    def __init__(self, baby_carrot: bool):
        """
        Inicializa una Zanahoria con su tipo.

        Args:
            baby_carrot: True si es baby carrot, False si es zanahoria normal.
        """
        super().__init__(
            agua=AGUA_INICIAL_ZANAHORIA,
            superficie=SUPERFICIE_ZANAHORIA,
            invernadero=False
        )
        self._baby_carrot = baby_carrot

    def get_baby_carrot(self) -> bool:
        """
        Obtiene si la zanahoria es tipo baby carrot.

        Returns:
            True si es baby carrot, False en caso contrario.
        """
        return self._baby_carrot

    def set_baby_carrot(self, baby_carrot: bool) -> None:
        """
        Establece si la zanahoria es tipo baby carrot.

        Args:
            baby_carrot: True para baby carrot, False para normal.
        """
        self._baby_carrot = baby_carrot

