import pytest

from main import calcular_resumen, leer_ventas

def test_calcular_resumen_agrupa_mismo_producto():
    # 1. Preparar: dos ventas del mismo producto
    ventas = [
        {'venta_id': '1', 'producto': 'Teclado', 'cantidad': 2, 'precio': 10.0},
        {'venta_id': '2', 'producto': 'Teclado', 'cantidad': 3, 'precio': 20.0},
    ]

    # 2. Actuar
    resumen = calcular_resumen(ventas)

    # 3. Verificar: un solo producto, con cantidades e ingresos sumados
    assert len(resumen) == 1
    assert resumen['Teclado']['cantidad'] == 5
    assert resumen['Teclado']['ingresos'] == 80.0

def test_leer_ventas_rechaza_cantidad_negativa(tmp_path):
    # 1. Preparar: un CSV temporal con una fila válida y una negativa
    archivo = tmp_path / "ventas.csv"
    archivo.write_text(
        "venta_id,producto,cantidad,precio\n"
        "1,Teclado,2,10.0\n"
        "2,Mouse,-3,15.0\n"
    )

    # 2. Actuar
    ventas = leer_ventas(archivo)

    # 3. Verificar: solo queda la venta válida
    assert len(ventas) == 1
    assert ventas[0] == {
        'venta_id': '1', 'producto': 'Teclado', 'cantidad': 2, 'precio': 10.0
    }


@pytest.mark.parametrize("fila_invalida", [
    pytest.param("2,,3,15.0", id="producto_vacio"),
    pytest.param("2,Mouse,0,15.0", id="cantidad_cero"),
    pytest.param("2,Mouse,3,abc", id="precio_no_numerico"),
    pytest.param("2,Mouse,3,nan", id="precio_nan"),
    pytest.param("2,Mouse,3", id="precio_faltante"),
    pytest.param("2,Mouse", id="cantidad_y_precio_faltantes"),
    pytest.param("2", id="solo_venta_id"),
])
def test_leer_ventas_rechaza_fila_invalida(tmp_path, fila_invalida):
    # 1. Preparar: una fila válida y la fila inválida de cada caso
    archivo = tmp_path / "ventas.csv"
    archivo.write_text(
        "venta_id,producto,cantidad,precio\n"
        "1,Teclado,2,10.0\n"
        f"{fila_invalida}\n"
    )

    # 2. Actuar
    ventas = leer_ventas(archivo)

    # 3. Verificar: solo queda la venta válida
    assert ventas == [
        {'venta_id': '1', 'producto': 'Teclado', 'cantidad': 2, 'precio': 10.0}
    ]


def test_calcular_resumen_lista_vacia():
    assert calcular_resumen([]) == {}
