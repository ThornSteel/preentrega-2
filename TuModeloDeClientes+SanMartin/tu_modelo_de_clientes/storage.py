# tu_modelo_de_clientes/storage.py
import json
from typing import List
from .client import Cliente

def guardar_clientes_a_json(clientes: List[Cliente], ruta: str):
    data = [c.to_dict() for c in clientes]
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def cargar_clientes_desde_json(ruta: str) -> List[Cliente]:
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [Cliente.from_dict(d) for d in data]
    except FileNotFoundError:
        return []
