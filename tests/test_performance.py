from __future__ import annotations

import logging

import pytest

from clients.vat_client import VatCheckerClient
from utils.assertions import assert_status_code, assert_within_threshold

logger = logging.getLogger(__name__)


@pytest.mark.performance
def test_validate_response_time_within_threshold(
    vat_client: VatCheckerClient,
    known_valid_vat: str,
    perf_threshold_ms: float,
) -> None:
    result = vat_client.validate(vat_number=known_valid_vat)

    logger.info(
        "VAT validate response time: %.2fms (threshold: %.2fms)",
        result.elapsed_ms,
        perf_threshold_ms,
    )
    print(
        f"\n[PERF] validate elapsed={result.elapsed_ms:.2f}ms "
        f"threshold={perf_threshold_ms:.2f}ms"
    )

    assert_status_code(result, 200)
    assert result.json()["registration_info"]["is_registered"] is True
    assert_within_threshold(result.elapsed_ms, perf_threshold_ms)
