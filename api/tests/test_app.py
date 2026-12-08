import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from app import app  # noqa: E402


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok", "service": "api-catalogo"}


def test_documentos_y_filtro_por_categoria():
    client = app.test_client()
    response = client.get("/api/documentos")
    filtrado = client.get("/api/documentos?categoria=Protocolos")

    assert response.status_code == 200
    assert len(response.get_json()) >= 1
    assert filtrado.status_code == 200
    assert all(item["categoria"] == "Protocolos" for item in filtrado.get_json())
