from __future__ import annotations

import pytest

from clients.vat_client import VatCheckerClient
from utils.assertions import assert_error_response, assert_status_code


@pytest.mark.negative
def test_invalid_access_key_returns_error(
    vat_client: VatCheckerClient,
    known_valid_vat: str,
) -> None:
    result = vat_client.validate(
        vat_number=known_valid_vat,
        access_key="invalid_access_key_12345",
    )
    body = result.json()

    assert_status_code(result, 401)
    assert_error_response(body)
    assert body["error"]["code"] == "invalid_api_key"


@pytest.mark.negative
def test_missing_access_key_returns_error(
    vat_client: VatCheckerClient,
    known_valid_vat: str,
) -> None:
    result = vat_client.validate(
        vat_number=known_valid_vat,
        include_access_key=False,
    )
    body = result.json()

    assert_status_code(result, 401)
    assert_error_response(body)
    assert body["error"]["code"] == "missing_api_key"


@pytest.mark.negative
def test_missing_vat_number_returns_error(vat_client: VatCheckerClient) -> None:
    result = vat_client.validate(include_vat_number=False)
    body = result.json()

    assert_status_code(result, 422)
    assert_error_response(body)
    assert "vat_number" in body.get("errors", {})


@pytest.mark.negative
def test_malformed_vat_number_is_rejected_or_marked_invalid(
    vat_client: VatCheckerClient,
) -> None:
    result = vat_client.validate(vat_number="NOT-A-VAT")
    body = result.json()

    assert_status_code(result, 422)
    assert_error_response(body)
