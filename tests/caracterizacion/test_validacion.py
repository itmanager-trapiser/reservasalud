"""Caracterización: qué responde la API cuando falta un campo obligatorio."""

from tests.caracterizacion.conftest import solicitud


def test_reservar_sin_paciente_devuelve_422(cliente):
    cuerpo = solicitud()
    del cuerpo["paciente"]

    r = cliente.post("/citas", json=cuerpo)

    assert r.status_code == 422
