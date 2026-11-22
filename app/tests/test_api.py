from fastapi.testclient import TestClient
from app.main import app
from pathlib import Path

client = TestClient(app)

SAMPLE_PDF = Path(__file__).parent / "assets" / "basic-text.pdf"


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == "Server is running"


def test_upload_document():
    with open(SAMPLE_PDF, "rb") as pdf_file:
        multipart_payload = [
            ("question", (None, "What is this PDF about?")),
            ("file", ("basic-text.pdf", pdf_file, "application/pdf")),
        ]
        response = client.post("/document/upload-pdf", files=multipart_payload)
        assert response.status_code == 200
        assert response.text is not None and len(response.text) > 0
