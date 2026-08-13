from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional

import requests

from config.settings import Settings, get_settings


@dataclass(frozen=True)
class ApiResponse:
    response: requests.Response
    elapsed_ms: float

    @property
    def status_code(self) -> int:
        return self.response.status_code

    def json(self) -> Any:
        return self.response.json()


class VatCheckerClient:
    """Thin Requests wrapper around vatcheckapi endpoints."""

    def __init__(self, settings: Optional[Settings] = None) -> None:
        self.settings = settings or get_settings()
        self._session = requests.Session()

    def close(self) -> None:
        self._session.close()

    def validate(
        self,
        vat_number: Optional[str] = None,
        access_key: Optional[str] = None,
        *,
        include_access_key: bool = True,
        include_vat_number: bool = True,
        extra_params: Optional[Mapping[str, Any]] = None,
    ) -> ApiResponse:
        """
        Call GET /v2/check.

        Auth is sent via the `apikey` header (preferred by vatcheckapi).
        - access_key=None with include_access_key=True uses the configured key.
        - include_access_key=False omits the key (missing-auth negative tests).
        - include_vat_number=False omits vat_number (missing-param negative tests).
        """
        params: dict[str, Any] = {}
        headers: dict[str, str] = {}

        if include_access_key:
            headers["apikey"] = (
                self.settings.require_access_key() if access_key is None else access_key
            )

        if include_vat_number and vat_number is not None:
            params["vat_number"] = vat_number

        if extra_params:
            params.update(extra_params)

        response = self._session.get(
            f"{self.settings.base_url}/v2/check",
            params=params,
            headers=headers,
            timeout=self.settings.request_timeout_seconds,
        )
        elapsed_ms = response.elapsed.total_seconds() * 1000
        return ApiResponse(response=response, elapsed_ms=elapsed_ms)
