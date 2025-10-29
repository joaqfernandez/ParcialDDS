"""Paquete del sistema de riego automatizado."""

from python_forestacion.riego.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control_riego_task import ControlRiegoTask

__all__ = [
    "TemperaturaReaderTask",
    "HumedadReaderTask",
    "ControlRiegoTask",
]