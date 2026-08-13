from __future__ import annotations

from typing import Any, Mapping

from jsonschema import validate

from clients.vat_client import ApiResponse
from schemas.validate_schema import ERROR_SCHEMA


def assert_status_code(api_response: ApiResponse, expected: int) -> None:
    assert api_response.status_code == expected, (
        f"Expected HTTP {expected}, got {api_response.status_code}: "
        f"{api_response.response.text}"
    )


def assert_error_response(body: Mapping[str, Any]) -> None:
    validate(instance=body, schema=ERROR_SCHEMA)
    assert body["message"]
    assert "error" in body or "errors" in body


def assert_within_threshold(elapsed_ms: float, threshold_ms: float) -> None:
    assert elapsed_ms < threshold_ms, (
        f"Response took {elapsed_ms:.2f}ms, exceeds threshold of {threshold_ms}ms"
    )
