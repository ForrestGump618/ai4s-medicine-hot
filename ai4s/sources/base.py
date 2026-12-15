from __future__ import annotations

import re
import time
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from ..config import USER_AGENT


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept": "*/*"})
    retry = Retry(
        total=2,
        connect=2,
        read=2,
        status=2,
        backoff_factor=1.0,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset(["GET", "HEAD"]),
        respect_retry_after_header=True,
    )
    adapter = HTTPAdapter(max_retries=retry, pool_connections=4, pool_maxsize=4)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


def clean_text(value: Any) -> str:
    text = str(value or "")
    text = re.sub(r"<[^>]+>", " ", text)
    return " ".join(text.replace("\u00a0", " ").split())


def clean_multiline(value: Any) -> str:
    text = str(value or "").replace("\r\n", "\n").replace("\r", "\n")
    paragraphs = [" ".join(p.split()) for p in text.split("\n")]
    return "\n".join(p for p in paragraphs if p)


class BaseAdapter:
    source_id = ""
    source_name = ""
    source_kind = ""
    homepage = ""
    item_type = "paper"

    def describe(self) -> dict[str, str]:
        return {
            "id": self.source_id,
            "name": self.source_name,
            "kind": self.source_kind,
            "homepage": self.homepage,
        }

    def get_json(self, session: requests.Session, url: str, *, params: dict[str, Any] | None = None, timeout: tuple[int, int] = (10, 30)) -> Any:
        response = session.get(url, params=params, timeout=timeout)
        response.raise_for_status()
        return response.json()

    def get_text(self, session: requests.Session, url: str, *, params: dict[str, Any] | None = None, timeout: tuple[int, int] = (10, 35)) -> str:
        response = session.get(url, params=params, timeout=timeout)
        response.raise_for_status()
        return response.text

    def fetch(self, now) -> list[dict[str, Any]]:
        started = time.monotonic()
        session = make_session()
        try:
            return self.collect(session, now)
        finally:
            session.close()

    def collect(self, session: requests.Session, now) -> list[dict[str, Any]]:
        raise NotImplementedError
