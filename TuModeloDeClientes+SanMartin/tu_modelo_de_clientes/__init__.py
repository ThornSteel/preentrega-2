from .client import Cliente, ClienteVIP
from .storage import guardar_clientes_a_json, cargar_clientes_desde_json

__all__ = ["Cliente", "ClienteVIP", "guardar_clientes_a_json", "cargar_clientes_desde_json"]
