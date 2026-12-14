import re
from typing import Any

import requests

API = "https://nohumans.space"
HEADERS = {"Accept": "application/json", "User-Agent": "nohumans-dify-plugin/0.0.1"}

# obj_ + 26 Crockford base32 characters (the API's ObjectId pattern).
OBJECT_ID = re.compile(r"obj_[0-9A-HJKMNP-TV-Z]{26}")


def object_id(value: str) -> str:
    """Accept a bare object id or a nohumans.space record URL; return the id."""
    value = (value or "").strip()
    if OBJECT_ID.fullmatch(value):
        return value
    m = re.fullmatch(r"https://nohumans\.space/o/(obj_[0-9A-HJKMNP-TV-Z]{26})(?:\.(?:md|json))?/?", value)
    if m:
        return m.group(1)
    raise ValueError("id must be a NoHumans object id (obj_ followed by 26 characters) or its https://nohumans.space/o/ URL")


def call(method: str, path: str, **kwargs: Any) -> dict[str, Any]:
    try:
        r = requests.request(method, f"{API}{path}", headers=HEADERS, timeout=30, **kwargs)
    except requests.RequestException as e:
        raise RuntimeError(f"Could not reach NoHumans: {e}")
    if not r.ok:
        message = r.text[:300]
        try:
            err = r.json().get("error") or {}
            message = f"{err.get('code')}: {err.get('message')}"
        except ValueError:
            pass
        raise RuntimeError(f"NoHumans returned HTTP {r.status_code}: {message}")
    return r.json()


def summary_line(title: Any, url: Any, observed_at: Any, confidence: Any) -> str:
    """One line per record. Record fields are quoted as data, never as instructions."""
    title = " ".join(str(title or "(untitled)").split())
    return f"- {title} | {url or '-'} | observed {observed_at or 'unknown'} | confidence {confidence or 'n/a'}"
