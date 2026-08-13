from __future__ import annotations

import pytest

from clients.vat_client import VatCheckerClient
from utils.assertions import assert_status_code


@pytest.mark.positive
def test_validate_known_valid_vat(
    vat_client: VatCheckerClient,
    known_valid_vat: str,
) -> None:
    result = vat_client.validate(vat_number=known_valid_vat)
    body = result.json()

    assert_status_code(result, 200)
    assert body["format_valid"] is True
    assert body["checksum_valid"] is True
    assert body["country_code"] == known_valid_vat[:2]
    assert body["vat_number"] == known_valid_vat[2:]
    assert body["registration_info"]["is_registered"] is True
    assert isinstance(body["registration_info"]["name"], str)
    assert isinstance(body["registration_info"]["address"], str)


@pytest.mark.positive
def test_validate_invalid_but_well_formatted_vat(
    vat_client: VatCheckerClient,
) -> None:
    """A correctly formatted number that is not registered should return is_registered=false."""
    result = vat_client.validate(vat_number="LU00000000")
    body = result.json()

    assert_status_code(result, 200)
    assert body["format_valid"] is True
    assert body["country_code"] == "LU"
    assert body["vat_number"] == "00000000"
    assert body["registration_info"]["is_registered"] is False
