from __future__ import annotations

import pytest

from clients.vat_client import VatCheckerClient
from config.settings import Settings, get_settings


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture(scope="session")
def access_key(settings: Settings) -> str:
    return settings.require_access_key()


@pytest.fixture(scope="session")
def known_valid_vat(settings: Settings) -> str:
    return settings.known_valid_vat


@pytest.fixture(scope="session")
def perf_threshold_ms(settings: Settings) -> float:
    return settings.perf_threshold_ms


@pytest.fixture
def vat_client(settings: Settings):
    client = VatCheckerClient(settings=settings)
    yield client
    client.close()
