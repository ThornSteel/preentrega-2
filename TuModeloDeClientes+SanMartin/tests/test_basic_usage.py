from tu_modelo_de_clientes.client import Cliente, ClienteVIP

def test_cliente_basico():
    c = Cliente("A", "a@ex.com", "dir", "tel", saldo=100)
    assert str(c).startswith("Cliente(")
    assert c.realizar_compra(50) is True
    assert c.saldo == 50

def test_cliente_vip_credito():
    v = ClienteVIP("B", "b@ex.com", "dir", "tel", saldo=0, descuento=0.1, limite_credito=200)
    assert v.realizar_compra(100) is True
