# My HScode 즐겨찾기 + 업로드 양식 예시 -- 디자인 문서

> Show Me The PRD로 생성됨 (2026-04-30)
> 대상 파일: `comtradedownloader.py`

---

## 문서 구성

| 문서 | 내용 | 언제 읽나 |
|------|------|----------|
| [01_PRD.md](./01_PRD.md) | 뭘 만드는지, 누가 쓰는지, 성공 기준 | 구현 시작 전 전체 맥락 파악 |
| [02_DATA_MODEL.md](./02_DATA_MODEL.md) | `my_hscodes.json` 구조, 예시 파일 형식 정의 | 저장 로직 구현 시 |
| [03_PHASES.md](./03_PHASES.md) | Phase별 기능 체크리스트 + 시작 프롬프트 | 구현 순서 결정 시 |
| [04_PROJECT_SPEC.md](./04_PROJECT_SPEC.md) | 함수 설계, DO NOT 목록, 테스트 방법 | AI에게 코드 시킬 때마다 |

---

## 한눈에 보는 기능 범위

```
Phase 1 (MVP) ─── 지금 구현
  ├─ CSV/TXT 업로드 양식 예시 expander + 예시 파일 다운로드
  ├─ My HScode 세트 저장 (이름 붙여 JSON 저장, 최대 5개)
  └─ My HScode 세트 불러오기 (버튼 클릭 → 코드 자동 로드)

Phase 2 ──────── Phase 1 안정화 후
  ├─ 세트 이름 변경
  ├─ 세트 삭제
  └─ 세트 상세 친보기 (저장된 코드 목록 확인)

Phase 3 ──────── 선택적
  ├─ JSON 전체 백업/복원
  ├─ 세트 복사
  └─ 세트별 색상 태그
```

---

## 다음 단계

**Phase 1을 바로 시작하려면:**

`03_PHASES.md`의 **Phase 1 시작 프롬프트**를 복사해서 Claude에게 붙여넣으세요.
반드시 `04_PROJECT_SPEC.md`를 함께 공유하세요.

---

## 미결 사항 (NEEDS CLARIFICATION)

- [ ] `my_hscodes.json` 저장 경로 확정 (앱 실행 디렉토리 vs `~/.comtrade/`)
- [ ] 5개 초과 시 정책: 저장 거부 vs 가장 오래된 세트 자동 교체
- [ ] My HScode 로드 + 파일 업로드 동시 상태일 때 코드 처리 방식 (병합 vs 대체)
- [ ] My HScode 로드 후 파일 업로더·콤보박스 초기화 여부
