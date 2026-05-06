# My HScode 즐겨찾기 -- 프로젝트 스펙

> AI가 코드를 짤 때 지켜야 할 규칙과 절대 하면 안 되는 것.
> 이 문서를 AI에게 항상 함께 공유하세요.

---

## 기술 스택

| 영역 | 선택 | 이유 |
|------|------|------|
| 프레임워크 | Streamlit (기존 유지) | 앱 전체가 Streamlit 기반, 변경 불필요 |
| 상태 관리 | `st.session_state` | Streamlit 표준 방식, 리런(rerun) 간 상태 유지 |
| 영구 저장 | `my_hscodes.json` (로컬 파일) | 단일 사용자 환경, DB 서버 불필요 |
| 직렬화 | Python 표준 `json` 모듈 | 외부 의존성 추가 없음 |
| 파일 다운로드 | `st.download_button` | Streamlit 내장 기능 |
| 언어 | Python 3.x (기존 유지) | 기존 코드베이스 일치 |

---

## 프로젝트 구조 (추가 파일)

```
comtrade_API downloader/
├── comtradedownloader.py   # 메인 앱 (여기에 기능 추가)
├── my_hscodes.json         # My HScode 저장 파일 (자동 생성)
├── hs_code_data.py         # 기존 HS 코드 데이터 (변경 금지)
└── PRD/                    # 이 문서들
```

---

## 핵심 함수 설계

### `load_my_hscodes() → dict`
- `my_hscodes.json` 파일이 존재하면 읽어 반환
- 없으면 `{"version": "1.0", "sets": []}` 반환
- JSON 파싱 오류 시 빈 store 반환 + `st.warning` 표시

### `save_my_hscodes(store: dict) → None`
- `my_hscodes.json`에 덮어쓰기 저장
- 저장 실패 시 `st.error` 표시

### `add_hs_set(store, name, codes, hierarchy, has_hierarchy) → dict`
- 최대 5개 제한 확인 → 초과 시 `st.warning` + 저장 거부
- 중복 이름 확인 → `st.warning` 표시 (덮어쓰기 허용 여부는 UX 결정 사항)
- 새 `HSCodeSet` dict 생성 후 `store["sets"]`에 append
- `save_my_hscodes` 호출

### `load_hs_set(set_id) → None`
- `st.session_state["my_hscode_loaded_codes"]` = codes
- `st.session_state["my_hscode_loaded_hierarchy"]` = hierarchy
- `st.session_state["my_hscode_loaded_has_hierarchy"]` = has_hierarchy
- `st.session_state["my_hscode_active_set_id"]` = set_id

---

## session_state 키 규칙

| 키 | 타입 | 설명 |
|----|------|------|
| `my_hscode_loaded_codes` | `list[str]` | 로드된 HS 코드 목록 |
| `my_hscode_loaded_hierarchy` | `dict` | 로드된 계층 정보 |
| `my_hscode_loaded_has_hierarchy` | `bool` | 계층 CSV 여부 |
| `my_hscode_active_set_id` | `str \| None` | 현재 활성 세트 ID (버튼 하이라이트용) |

> 기존 `session_state` 키(`hs_combo_select`, `hs_digit_level` 등)와 충돌하지 않도록 `my_hscode_` 접두사 사용

---

## UI 배치 규칙

```
[ 서소 3. 연도 및 품목 ]  ← section_header("3", ...)
────────────────────────────────────────
  My HScode 카드
  ├─ [곡물류 (12개)] [과채류 (5개)] [신선육 (8개)]   ← st.button 가로 배열
  └─ 이름: [________] [현재 세트 저장]
────────────────────────────────────────
  col3 | col4
  HS 코드 파일 (CSV/TXT) 업로드    | 연도 선택
  [양식 예시 보기 ▼]               |
  또는 HS 코드 직접 선택 (콤보박스) |
```

---

## 절대 하지 마 (DO NOT)

- [ ] **기존 `parse_hs_file` 함수를 수정하지 마** — 기존 업로드 로직은 그대로 유지
- [ ] **기존 `get_comtrade_data`, `preprocess_dataframe` 함수를 수정하지 마**
- [ ] **`st.session_state`의 기존 키(`hs_combo_select`, `hs_digit_level`, `download_format`)를 덮어쓰지 마**
- [ ] **`my_hscodes.json`에 API 키나 개인 정보를 저장하지 마** — HS 코드 데이터만 저장
- [ ] **5개 제한을 조용히 무시하지 마** — 항상 사용자에게 명시적 안내
- [ ] **JSON 저장 실패를 무시하지 마** — 반드시 `st.error`로 사용자에게 알림
- [ ] **My HScode 로드가 파일 업로드를 물리적으로 삭제하지 마** — session_state 주입 방식으로만 처리
- [ ] **기존 accent_divider, section_header 스타일 함수를 변경하지 마**

---

## 항상 해 (ALWAYS DO)

- [ ] My HScode 섹션 추가 시 기존 `accent_divider()` + `section_header()` 스타일 함수 사용
- [ ] 코드 주석은 한국어로 작성
- [ ] `my_hscodes.json` 없을 때 자동 생성 (오류 발생 금지)
- [ ] My HScode에서 로드된 코드는 파일 업로드 코드보다 우선 적용 (병합 가능하도록 설계)
- [ ] 세트 버튼에 현재 활성 세트 하이라이트 표시

---

## 테스트 방법

```bash
# 로컬 실행
streamlit run comtradedownloader.py

# 수동 테스트 체크리스트
# 1. my_hscodes.json 없는 상태에서 앱 실행 → 오류 없이 시작
# 2. CSV 파일 업로드 후 이름 입력 → 저장 → my_hscodes.json 생성 확인
# 3. 앱 재시작 → 저장된 세트 버튼 표시 확인
# 4. 세트 버튼 클릭 → Comtrade 조회 성공 확인
# 5. 6번째 세트 저장 시도 → 경고 메시지 표시 확인
# 6. 예시 파일 다운로드 버튼 → CSV/TXT 파일 정상 다운로드 확인
```

---

## 환경변수

| 변수명 | 설명 | 설정 위치 |
|--------|------|-----------|
| 없음 | My HScode 기능은 환경변수 불필요 | — |

> `my_hscodes.json` 저장 경로를 환경변수로 제어하려면 Phase 3에서 추가

---

## [NEEDS CLARIFICATION]

- [ ] My HScode 로드와 파일 업로드가 동시에 되어있을 때 코드 병합 방식 (합치기 vs 대체)
- [ ] 5개 초과 시 정책: 저장 거부 vs 가장 오래된 세트 자동 교체
