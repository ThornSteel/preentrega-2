# tu_modelo_de_clientes/example.py
from .client import Cliente, ClienteVIP
from .storage import guardar_clientes_a_json, cargar_clientes_desde_json

def ejemplo_uso():
    c1 = Cliente("Martín San Martín", "martin@example.com", "Calle Falsa 123", "+54-9-11-0000-0000", saldo=500.0)
    c2 = ClienteVIP("Lucía Pérez", "lucia@example.com", "Av. Siempre Viva 742", "+54-9-11-1111-1111", saldo=100.0, descuento=0.15, limite_credito=500.0)

    clientes = [c1, c2]

    print("Lista inicial:")
    for c in clientes:
        print(c, "| saldo:", c.saldo)

    ok = c1.realizar_compra(120.0)
    print("Compra c1 120 ->", "OK" if ok else "FALLO", "| saldo ahora:", c1.saldo)

    ok2 = c2.realizar_compra(300.0)
    print("Compra c2 300 ->", "OK" if ok2 else "FALLO", "| saldo ahora:", c2.saldo)

    ruta = "clientes_guardados.json"
    guardar_clientes_a_json(clientes, ruta)
    print("Clientes guardados en", ruta)

    cargados = cargar_clientes_desde_json(ruta)
    print("Clientes cargados desde archivo:")
    for c in cargados:
        print(c, "| saldo:", c.saldo)

if __name__ == "__main__":
    ejemplo_uso()
