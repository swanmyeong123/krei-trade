"""My HScode 즐겨찾기 — JSON 스토리지 모듈"""

import json
import os
import uuid
from datetime import datetime

_STORE_PATH = os.path.join(os.path.dirname(__file__), "my_hscodes.json")
_MAX_SETS = 5
_VERSION = "1.0"


def load_my_hscodes() -> dict:
    """my_hscodes.json 읽기 — 없거나 파싱 오류 시 빈 스토어 반환"""
    if not os.path.exists(_STORE_PATH):
        return {"version": _VERSION, "sets": []}
    try:
        with open(_STORE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        if "sets" not in data:
            return {"version": _VERSION, "sets": []}
        return data
    except Exception:
        return {"version": _VERSION, "sets": []}


def save_my_hscodes(store: dict) -> str:
    """스토어를 my_hscodes.json에 저장 — 실패 시 오류 메시지 반환, 성공 시 빈 문자열"""
    try:
        with open(_STORE_PATH, "w", encoding="utf-8") as f:
            json.dump(store, f, ensure_ascii=False, indent=2)
        return ""
    except Exception as e:
        return f"저장 실패: {e}"


def add_hs_set(
    store: dict,
    name: str,
    codes: list,
    hierarchy: dict,
    has_hierarchy: bool,
) -> tuple[dict, str]:
    """
    HS 코드 세트를 스토어에 추가한다.
    동일 이름이 있으면 덮어쓴다. 최대 5개 제한(신규 추가 시).
    Returns: (updated_store, error_msg) — 성공 시 error_msg는 빈 문자열
    """
    sets = store.get("sets", [])
    name = name.strip()

    # 동일 이름 세트 검색 (덮어쓰기)
    existing_idx = next((i for i, s in enumerate(sets) if s["name"] == name), None)

    if existing_idx is None:
        # 신규 추가 — 5개 제한 확인
        if len(sets) >= _MAX_SETS:
            return store, (
                f"My HScode는 최대 {_MAX_SETS}개까지 저장할 수 있습니다. "
                f"기존 세트를 삭제한 후 다시 시도하세요."
            )
        new_set = {
            "id": str(uuid.uuid4()),
            "name": name,
            "codes": codes,
            "hierarchy": hierarchy,
            "has_hierarchy": has_hierarchy,
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "updated_at": datetime.now().isoformat(timespec="seconds"),
        }
        sets.append(new_set)
    else:
        # 덮어쓰기
        sets[existing_idx].update({
            "codes": codes,
            "hierarchy": hierarchy,
            "has_hierarchy": has_hierarchy,
            "updated_at": datetime.now().isoformat(timespec="seconds"),
        })

    updated_store = {**store, "sets": sets}
    return updated_store, ""


def delete_hs_set(store: dict, set_id: str) -> dict:
    """set_id에 해당하는 세트 삭제 후 업데이트된 스토어 반환"""
    sets = [s for s in store.get("sets", []) if s["id"] != set_id]
    return {**store, "sets": sets}
