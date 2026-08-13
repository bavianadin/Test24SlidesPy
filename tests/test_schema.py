from __future__ import annotations

import pytest
from jsonschema import validate

from clients.vat_client import VatCheckerClient
from schemas.validate_schema import ERROR_SCHEMA, VALIDATE_SUCCESS_SCHEMA
from utils.assertions import assert_status_code


@pytest.mark.schema
def test_success_response_matches_schema(
    vat_client: VatCheckerClient,
    known_valid_vat: str,
) -> None:
    result = vat_client.validate(vat_number=known_valid_vat)
    body = result.json()

    assert_status_code(result, 200)
    validate(instance=body, schema=VALIDATE_SUCCESS_SCHEMA)


@pytest.mark.schema
def test_error_response_matches_schema(
    vat_client: VatCheckerClient,
    known_valid_vat: str,
) -> None:
    result = vat_client.validate(
        vat_number=known_valid_vat,
        access_key="definitely_not_a_real_key",
    )
    body = result.json()

    assert_status_code(result, 401)
    validate(instance=body, schema=ERROR_SCHEMA)
