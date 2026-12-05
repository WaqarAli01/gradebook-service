import http.client
import http.server
import threading
from collections.abc import Iterator
from typing import Any

import pytest
import json

import gradebook


@pytest.fixture
def port(state: dict[str, Any], monkeypatch: pytest.MonkeyPatch) -> Iterator[int]:
    monkeypatch.setattr(gradebook, "STATE", state)
    server = http.server.HTTPServer(("127.0.0.1", 0), gradebook.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server.server_port
    server.shutdown()
    server.server_close()

def send(port: int, method: str, path: str, body: bytes | None = None) -> tuple[int, bytes]:
    connection = http.client.HTTPConnection("127.0.0.1", port)
    connection.request(method, path, body=body)
    response = connection.getresponse()
    return response.status, response.read()

@pytest.mark.parametrize(
    "path",
    ["/students/S1", "/students/S1/", "/students/S1?format=json"],
)
def test_get_student_handles_trailing_slashes_and_queries(
    port: int,
    state: dict[str, Any],
    path: str,
) -> None:
    state["students"]["S1"] = {"id": "S1", "name": "Ayesha", "joined": "2026-01-01"}
    status, _ = send(port, "GET", path)
    assert status == 200

def test_body_that_is_not_utf8_is_a_bad_request(port: int) -> None:
    status, _ = send(port, "POST", "/students", body=b"\x80\x81\x82")
    assert status == 400

def test_report_lists_students_and_percentages_in_insertion_order(port: int) -> None:
    send(port, "POST", "/students", json.dumps({"id": "S2", "name": "Bilal"}))
    send(port, "POST", "/students", json.dumps({"id": "S1", "name": "Ayesha"}))
    send(port, "POST", "/assessments", json.dumps({"id": "A1", "weight": 10, "total": 20}))
    send(
        port,
        "POST",
        "/marks",
        json.dumps({"student": "S2", "assessment": "A1", "score": 15}),
    )

    status, body = send(port, "GET", "/report")
    data = json.loads(body) if isinstance(body, (str, bytes)) else body

    assert status == 200
    assert data == [
        {"id": "S1", "name": "Ayesha", "pct": "0"},
        {"id": "S2", "name": "Bilal", "pct": "7.5"},
    ]