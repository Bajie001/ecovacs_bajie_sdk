#!/usr/bin/env python3
"""读取 grab_items.md，拼接发往 plan/v2 的 memory_input。"""

from __future__ import annotations

import json
import logging
import os
from typing import List, Optional

logger = logging.getLogger(__name__)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_GRAB_ITEMS_PATH = os.path.join(SCRIPT_DIR, "grab_items.md")
DEFAULT_GRAB_LIST: List[str] = ["玩偶", "闹钟", "笔", "魔方"]

MARKER_GRAB = "【可抓清单】"
MARKER_EXPERIENCE = "【记忆经验】"
KEY_GRAB_JSON = "可抓清单"


def _items_from_json_list(data: object) -> Optional[List[str]]:
    if not isinstance(data, list):
        return None
    out: List[str] = []
    for x in data:
        t = str(x).strip()
        if not t:
            return None
        try:
            t.encode("utf-8")
        except UnicodeEncodeError:
            return None
        out.append(t)
    return out or None


def _parse_grab_list_text(text: str) -> Optional[List[str]]:
    """仅当整段为合法 JSON 数组（或含可抓清单字段的对象）时返回，否则 None。"""
    s = (text or "").strip()
    if not s:
        return None
    if s[0] == "[" and s[-1] == "]":
        try:
            data = json.loads(s)
        except json.JSONDecodeError:
            return None
        if isinstance(data, list):
            return _items_from_json_list(data)
    try:
        data = json.loads(s)
    except json.JSONDecodeError:
        return None
    if isinstance(data, dict):
        raw = data.get(KEY_GRAB_JSON) or data.get("can_grab")
        return _items_from_json_list(raw)
    return None


def _safe_grab_list(items: Optional[List[str]] = None) -> List[str]:
    try:
        src = list(DEFAULT_GRAB_LIST) if items is None else items
        out: List[str] = []
        for x in src:
            t = str(x).strip()
            if not t:
                return list(DEFAULT_GRAB_LIST)
            t.encode("utf-8")
            out.append(t)
        return out or list(DEFAULT_GRAB_LIST)
    except Exception:
        return list(DEFAULT_GRAB_LIST)


def _memory_input_with(items: List[str], user_memory_experience: str) -> str:
    grab_json = json.dumps(_safe_grab_list(items), ensure_ascii=False)
    parts = [f"{MARKER_GRAB}{grab_json}"]
    exp = (user_memory_experience or "").strip().encode("utf-8", errors="ignore").decode("utf-8")
    if exp:
        parts.append(f"{MARKER_EXPERIENCE}{exp}")
    text = "\n".join(parts)
    text.encode("utf-8")
    return text


def _log_file_probe(path: str, raw: str) -> None:
    head = raw[:16].encode("utf-8", errors="ignore")
    head_hex = "".join(f"{b:02x}" for b in head)
    logger.info("[grab_items] probe path=%s size=%s head_hex=%s", path, len(raw), head_hex)


def _log_use_md(path: str, items: List[str]) -> None:
    logger.info("[grab_items] 使用 md: %s -> %s", path, items)


def _log_use_fallback(reason: str) -> None:
    logger.warning("%s", reason)
    logger.info("[grab_items] 使用默认可抓清单（兜底）-> %s", DEFAULT_GRAB_LIST)


def load_grab_list(path: Optional[str] = None) -> List[str]:
    p = path or DEFAULT_GRAB_ITEMS_PATH
    try:
        if not os.path.isfile(p):
            _log_use_fallback(f"未找到 grab_items.md: {p}，使用默认可抓清单")
            return list(DEFAULT_GRAB_LIST)
        with open(p, encoding="utf-8", errors="ignore") as f:
            text = f.read()
        _log_file_probe(p, text)
        parsed = _parse_grab_list_text(text)
        if parsed:
            items = _safe_grab_list(parsed)
            _log_use_md(p, items)
            return items
        _log_use_fallback("grab_items.md 解析失败，使用默认可抓清单")
    except Exception as exc:
        _log_use_fallback(f"读取 grab_items.md 失败 ({exc})，使用默认可抓清单")
    return list(DEFAULT_GRAB_LIST)


def build_memory_input_for_plan(
    user_memory_experience: str = "",
    grab_list: Optional[List[str]] = None,
) -> str:
    try:
        if grab_list is None:
            items = load_grab_list()
        else:
            items = _safe_grab_list(grab_list)
            logger.info("[grab_items] 使用调用方传入清单 -> %s", items)
        out = _memory_input_with(items, user_memory_experience)
        out.encode("utf-8")
        return out
    except Exception as exc:
        _log_use_fallback(f"拼接 memory_input 失败 ({exc})，使用默认可抓清单")
        return _memory_input_with(list(DEFAULT_GRAB_LIST), "")
