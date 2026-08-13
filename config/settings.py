from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    base_url: str
    access_key: str
    request_timeout_seconds: float
    perf_threshold_ms: float
    known_valid_vat: str

    def require_access_key(self) -> str:
        key = self.access_key.strip()
        if not key or key == "your_access_key_here":
            raise RuntimeError(
                "ACCESS_KEY is missing or still a placeholder. "
                "Copy .env.example to .env and set your vatcheckapi access key."
            )
        return key


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings(
        base_url=os.getenv("BASE_URL", "https://api.vatcheckapi.com").rstrip("/"),
        access_key=os.getenv("ACCESS_KEY", ""),
        request_timeout_seconds=float(os.getenv("REQUEST_TIMEOUT_SECONDS", "10")),
        perf_threshold_ms=float(os.getenv("PERF_THRESHOLD_MS", "5000")),
        known_valid_vat=os.getenv("KNOWN_VALID_VAT", "LU26375245"),
    )
