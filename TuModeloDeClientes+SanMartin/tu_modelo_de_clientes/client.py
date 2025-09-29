# tu_modelo_de_clientes/client.py
import json
from typing import Dict

class Cliente:
    """
    Clase Cliente: modela un cliente de una página de compras.
    Atributos mínimos: nombre, email, direccion, telefono
    """
    def __init__(self, nombre: str, email: str, direccion: str, telefono: str, saldo: float = 0.0):
        self.nombre = nombre
        self.email = email
        self.direccion = direccion
        self.telefono = telefono
        self.saldo = float(saldo)

    def __str__(self):
        return f"Cliente({self.nombre} | {self.email})"

    def actualizar_direccion(self, nueva_direccion: str):
        self.direccion = nueva_direccion
        return True

    def realizar_compra(self, monto: float) -> bool:
        monto = float(monto)
        if monto <= 0:
            raise ValueError("El monto debe ser positivo.")
        if self.saldo >= monto:
            self.saldo -= monto
            return True
        return False

    def to_dict(self) -> Dict:
        return {
            "nombre": self.nombre,
            "email": self.email,
            "direccion": self.direccion,
            "telefono": self.telefono,
            "saldo": self.saldo
        }

    @classmethod
    def from_dict(cls, d: Dict):
        return cls(d["nombre"], d["email"], d["direccion"], d["telefono"], d.get("saldo", 0.0))


class ClienteVIP(Cliente):
    """
    ClienteVIP hereda de Cliente. Tiene descuento y límite de crédito.
    """
    def __init__(self, nombre: str, email: str, direccion: str, telefono: str,
                 saldo: float = 0.0, descuento: float = 0.1, limite_credito: float = 1000.0):
        super().__init__(nombre, email, direccion, telefono, saldo)
        self.descuento = float(descuento)
        self.limite_credito = float(limite_credito)

    def __str__(self):
        return f"ClienteVIP({self.nombre} | {self.email})"

    def precio_con_descuento(self, monto: float) -> float:
        return monto * (1 - self.descuento)

    def realizar_compra(self, monto: float) -> bool:
        monto = float(monto)
        precio = self.precio_con_descuento(monto)
        if self.saldo >= precio:
            self.saldo -= precio
            return True
        if precio <= self.saldo + self.limite_credito:
            self.saldo -= precio
            return True
        return False
