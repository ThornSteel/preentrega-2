# TuModeloDeClientes+SanMartin

Proyecto para modelado de Clientes con POO.
Contiene:
- `tu_modelo_de_clientes/` (paquete)
  - `client.py` : clases Cliente y ClienteVIP
  - `storage.py` : funciones para guardar/cargar JSON
  - `example.py` : demo de uso
- `PRE_ENTREGA_1_ArmaTuLogin+San Martin.py` : entrega #1 (login)
- `setup.py`, `pyproject.toml`, `MANIFEST.in`
- `tests/` : tests básicos (opcional)

## Cómo probar
Desde la raíz del proyecto (donde está este README) puedes ejecutar:

```bash
python -c "from tu_modelo_de_clientes.example import ejemplo_uso; ejemplo_uso()"
```

Esto imprimirá la demo y generará `clientes_guardados.json` en la carpeta actual.
