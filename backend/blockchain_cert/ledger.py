from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

from django.conf import settings
from django.utils import timezone


def _ledger_path() -> Path:
    return Path(settings.BLOCKCHAIN_LEDGER_PATH)


def _ensure_ledger_dir() -> None:
    path = _ledger_path()
    path.parent.mkdir(parents=True, exist_ok=True)


def load_ledger() -> List[Dict[str, Any]]:
    path = _ledger_path()
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return data
    except json.JSONDecodeError:
        pass
    return []


def save_ledger(blocks: List[Dict[str, Any]]) -> None:
    _ensure_ledger_dir()
    path = _ledger_path()
    with path.open("w", encoding="utf-8") as f:
        json.dump(blocks, f, indent=2, sort_keys=True)


def _compute_hash(payload: Dict[str, Any], previous_hash: str) -> str:
    body = {
        "payload": payload,
        "previous_hash": previous_hash,
    }
    payload_str = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload_str.encode("utf-8")).hexdigest()


def append_block(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Append a new block to the local JSON ledger and return it."""

    blocks = load_ledger()
    previous_hash = blocks[-1]["hash"] if blocks else "0" * 64
    block_hash = _compute_hash(payload, previous_hash)

    block = {
        "hash": block_hash,
        "previous_hash": previous_hash,
        "payload": payload,
        "timestamp": timezone.now().isoformat(),
    }
    blocks.append(block)
    save_ledger(blocks)
    return block


def find_block_by_hash(target_hash: str) -> Optional[Dict[str, Any]]:
    blocks = load_ledger()
    for block in blocks:
        if block.get("hash") == target_hash:
            return block
    return None
