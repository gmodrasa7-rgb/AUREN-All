# 헌법 자료실 통합 레지스트리 v1.0

- 문서 ID: AUREN-CONST-REGISTRY-001
- 작성일: 2026-12-29
- 상태: NAVIGATION / GOVERNANCE METADATA
- 권위: 이 문서는 헌법의 내용을 새로 제정하거나 개정하지 않는다. 저장소·문서·버전·검증 상태의 위치와 관계만 등록한다.
- 변경 원칙: 기존 원문·판본·실패·반례·미완료 시험을 삭제하거나 덮어쓰지 않는다.

## 1. 목적

이 레지스트리는 여러 저장소에 흩어진 헌법 문서의 정본 위치, 계보, 상태, 소유 범위 및 교차 참조를 한곳에서 찾게 한다. 이 문서 자체는 어떤 헌법의 상위 정본도 아니다.

## 2. 헌법 계보와 정본 위치

| 계보 ID | 문서군 | 정본/보존 위치 | 현재 확인 상태 | 권한 경계 |
|---|---|---|---|---|
| AG-OPS | AUREN / AG 운영 헌법 | [governance/AG_CONSTITUTION_v1.md](AG_CONSTITUTION_v1.md) | AUREN-All main에 공개된 운영 헌법 v1 | AUREN 연구·지식·실행 운영 규칙. OCP-NES의 사회·존재 헌법을 대신하지 않음 |
| OCP-NES | 고지능체 공존·자발적 공동발전 헌법 | [OCP-NES v4.0-DRAFT](OCP_NES_HIGH_INTELLIGENCE_CONSTITUTION_v4_DRAFT_2026-12-21.md) | v4.0-DRAFT가 PR #20을 통해 main에 수록됨. 채택·법적 효력·실증 검증 아님 | OCP-NES 특화 규범 초안. Project Intersection 공개 헌법과 별도 계보 |
| PI-CONST | Project Intersection 공존 헌법 | [공개 버전 자료실](https://github.com/gmodrasa7-rgb/project-intersection-public/tree/main/constitution/versions) | v0.5·v0.6 Draft 보존. PR #420의 계보 교차표시는 별도 Draft PR | Project Intersection 연구 계보. OCP-NES v4와 병합된 정본이 아님 |
| OCP-PRIVATE | OCP 플랫폼·구현 연구 헌장 | 비공개 저장소 `gmodrasa7-rgb/rgbm-lab-improvements`의 OCP v0.15 및 정본 색인 | 비공개 연구 정본. 이 공개 저장소에는 원문 복제하지 않음 | OCP 플랫폼·체화·연구 구현 규격. OCP-NES와 연결되는 하위 연구일 수 있으나 동일 문서가 아님 |

## 3. 현재 판본 및 PR 계보

### 3.1 OCP-NES

- main 정본 경로: `governance/OCP_NES_HIGH_INTELLIGENCE_CONSTITUTION_v4_DRAFT_2026-12-21.md`
- PR #20: v4.0-DRAFT를 main에 추가한 병합 PR. PR 본문은 파일 blob SHA가 이전 PR #18 원본과 동일하다고 기록한다.
- PR #18: 동일 v4 내용의 원래 Draft 계보. 별도 역사·검토 기록으로 보존하며 두 PR을 서로 다른 헌법 판본으로 세지 않는다.
- PR #12~#17: v2·v3 및 해결 부록의 역사적 Draft 계보. v4의 정본과 혼합하거나 독립 채택본으로 세지 않는다.
- CF4-01~28: 시험 명세. 실행 완료로 간주하지 않으며 기존 기록상 NOT_RUN.

### 3.2 Project Intersection

- v0.5와 v0.6은 `project-intersection-public/constitution/versions/`에 별도 스냅샷으로 보존된다.
- PR #417은 버전 자료실을 main에 반영한 병합 PR이다.
- PR #420은 README·버전 색인·계보 교차참조를 보완하는 Draft PR이며, 확인 시점에는 미병합이다.
- v0.6은 v0.5 전문을 포함한 대화 기반 전사본이다. 두 파일의 유사성은 보존 목적의 중복이며, 별도 독립 헌법이 두 개 성립했다는 뜻이 아니다.

### 3.3 AUREN / AG

- `governance/AG_CONSTITUTION_v1.md`는 AUREN/AG의 운영 규범이다.
- OCP-NES 및 Project Intersection 헌법의 조항을 복제해 통합하지 않는다.
- 연구·검증·실행 운영 원칙과 프로젝트 자체의 규범적 목적을 구분한다.

## 4. 중복·스파게티 방지 규칙

1. **한 계보, 한 정본 위치:** 각 계보의 현행 정본은 하나의 명시된 경로만 가진다.
2. **역사판은 보존 전용:** 구버전은 수정하지 않는다. 정정은 새 버전과 변경 원장으로 남긴다.
3. **요약은 정본이 아님:** README·목차·레지스트리에는 요약과 링크만 둔다. 조항 전문을 재복사하지 않는다.
4. **교차참조는 방향을 표시:** 상위 목적, 하위 규격, 증거, 실험, 역사 원문을 구분하고 단순 링크를 승격·채택으로 해석하지 않는다.
5. **조항 ID 안정화:** 조항을 이동·분할·병합할 때 기존 ID를 폐기하지 말고 이전/후속 ID 매핑을 기록한다.
6. **주장-근거-시험 연결:** 각 핵심 조항은 근거 출처, 경쟁 가설, 반례, 시험 ID, 실행 상태 및 미해결 항목으로 추적 가능해야 한다.
7. **중복 감지 후 삭제 금지:** 동일·유사 문서는 먼저 SHA-256, 문장 유사도, 조항 의미를 비교한다. 정확한 복제, 파생 요약, 독립 제안, 역사적 중복을 분류하고 원본을 확인하기 전 삭제하지 않는다.
8. **상태를 혼합하지 않음:** DRAFT, PROPOSED, NOT_RUN, INDETERMINATE, FAILED, VERIFIED는 서로 대체할 수 없다.
9. **정본 승격은 별도 게이트:** PR 병합, 문서 작성, CI 통과만으로 규범 채택·실증 검증을 선언하지 않는다.
10. **변경은 되돌릴 수 있어야 함:** 변경 사유·영향 조항·근거·반례·시험 결과·복구 경로를 PR에 기록한다.

## 5. 권장 자료실 구조

향후 각 헌법 계보의 내부 자료는 다음 논리 구조로 정리한다. 기존 파일을 한 번에 이동하지 않고, 먼저 색인과 ID 매핑을 만든 뒤 단계적으로 적용한다.

- `constitution/<lineage>/CURRENT.md`: 현행 정본을 가리키는 단일 진입점
- `constitution/<lineage>/versions/`: 불변 버전 스냅샷
- `constitution/<lineage>/articles/`: 조항별 ID·상태·변경·의존관계 색인
- `constitution/<lineage>/evidence/`: 원문 출처·선행연구·근거 평가
- `constitution/<lineage>/falsification/`: 반례·시험 명세·실행 결과
- `constitution/<lineage>/decisions/`: 채택·보류·기각·정정 결정 원장
- `constitution/<lineage>/crosswalk/`: 계보 간 대응·충돌·비동일성 지도

이 구조는 제안이며, 기존 정본 경로를 즉시 이동하거나 대체하지 않는다.

## 6. 미해결 감사 항목

- OCP-NES v4.0의 54개 조항과 CF4-01~28 사이의 조항별 추적표 작성 및 시험 실행 여부 재검증.
- OCP-NES v2/v3/v4의 조항 단위 계보·삭제·분할·병합 차이표 작성.
- Project Intersection v0.5/v0.6의 조항 단위 동일성·변경 분석. v0.6의 전사 충실도는 별도 검증 필요.
- OCP v0.15와 OCP-NES v4의 개념 중복·차이·상위/하위 의존관계 감사. 비공개 자료는 공개 저장소에 복사하지 않음.
- ICM, IndCM, LR/PR/ER 등 용어의 계보별 정의 충돌과 사용 범위 매핑.
- 창작 기반 보존, 희소자원 실현 가능성, 감사 독립성 등 기존 미해결 결함의 후속 연구 연결.
- 레지스트리 링크의 자동 유효성 검사 및 중복 문서 탐지 CI는 아직 구현되지 않음.

## 7. 검증 경계

- 이 레지스트리는 현재 확인된 저장소 파일·PR 메타데이터를 바탕으로 한 탐색 및 거버넌스 색인이다.
- 헌법 전문의 완전성, 조항 간 논리적 일관성, 법적 효력, 실제 운영 가능성 또는 실증적 타당성을 입증하지 않는다.
- 공개 저장소에 연결된 비공개 OCP 자료의 원문·개인정보·내부 구현 세부사항은 공개하지 않는다.
- 링크와 상태는 후속 감사에서 다시 확인해야 한다.
