---
artifact_class: original_definition_recovery_and_construct_validity_audit
title: UOET-AIC-05/06 원본 정의 회수 및 5방법 독립 재검수
version: 0.1
date: 2026-12-31
status: PROPOSED_NOT_CANONICAL
branch: research/uoet-five-method-reaudit-20261231
base_commit: 59a69f911f537e24abab6773f8d576a3c4a3e884
empirical_validation: DESK_AUDIT_AND_SOURCE_ARCHAEOLOGY_ONLY
experiments: NOT_RUN
independent_review: NOT_RUN
independent_replication: NOT_RUN
canonical_authority: NONE
---

# UOET-AIC-05/06 원본 정의 회수 및 5방법 독립 재검수 v0.1

## 0. 목적과 범위

PR #39의 재개 규칙과 사용자가 요구한 누적 연구 원칙에 따라 AIC-05/AIC-06의 원본 정의·승인 계보를 다섯 개의 서로 다른 검수 방법으로 재조사한다. 직전 생애주기 자원수지 v0.4의 다섯 검수를 반복하지 않는다.

이번 검수의 목표는 누락된 정의를 추측해 채우는 것이 아니다. 실제 원본이 어디까지 회수됐는지, 누가 어떤 표현을 처음 사용했는지, 현재 교차표가 어느 수준까지 정당화되는지를 판정한다.

- 정본 변경: 없음.
- PR #37 및 PR #40 수정·병합: 없음.
- PR #39 Draft branch에만 누적.
- AIC-05/06 정의 신규 제정: 하지 않음.
- 실험·시뮬레이션: NOT_RUN.
- 독립 외부 검토·재현: NOT_RUN.
- 판정 단위: 출처·개념·측정·시험 명세. 실제 공존이나 정체성 연속성의 실증이 아님.

## 1. 현재 회수한 핵심 원본과 식별정보

### 1.1 AIC 연구 원본 7개

저장소: `gmodrasa7-rgb/AUREN-All`  
원본 브랜치: `research/uoet-aic-v0.1-20261230`

| 원본 | Git blob SHA |
|---|---|
| `docs/research/organic-embodiment/UOET-AIC-RESEARCH-LEDGER_v0.1_KO.md` | `4406efb1bcc991e90ebedbc8c008ba0f1d96e5a1` |
| `docs/research/organic-embodiment/UOET-AIC-RESEARCH-LEDGER_v0.2_KO.md` | `de6743008775b02b1da1ba8cc1782b34e85dd4ac` |
| `docs/research/organic-embodiment/UOET-AIC-RESEARCH-LEDGER_v0.3_KO.md` | `043cabfafb22c82b92e859d2ba37abbd85ce9561` |
| `docs/research/organic-embodiment/UOET-AIC-RESEARCH-LEDGER_v0.4_KO.md` | `99da93ce9d81016feae6653e472d36ccf7295380` |
| `docs/research/organic-embodiment/UOET-AIC-AG-COMPARATIVE-RESEARCH_v0.3_KO.md` | `22b0c5a81251ecacbbb92fa2b9cc0e4058c02725` |
| `docs/research/organic-embodiment/UOET-AIC-HUMANOID-COMMON-BASELINE-ARGUMENT_v0.1_KO.md` | `7ff5174fe46387850c1a591fc738c79d88c617e6` |
| `docs/research/organic-embodiment/UOET-AIC-HUMANOID-COMMON-BASELINE-ARGUMENT_v0.2_KO.md` | `90a4ca7f74dadc6268112e995223b1e132f42e18` |

7개 원본의 전체 본문을 검색했다. AIC-05/AIC-06의 개별 식별자·세부 규격·원래 시험 ID·수치 임계값·승인 이력은 확인되지 않았다.

### 1.2 추가 역사 자료

- AUREN-All `research/ai-transition-coexistence-20261229/research/AI_TRANSITION_COEXISTENCE_OPERATING_MODEL_PROPOSAL_v0.1_2026-12-29.md`, blob `f34b5daaf0d5e3b97b2a215ffc389d6651b18b39`.
- rgbm-lab-improvements `archive/recovery_sources/ORGANIC_EMBODIMENT_CONVERSATION_RECOVERY_v0_2_2026-12-19_KO.md`, blob `2e7aa288f280dad8ec438a98620e964c4c9456bd`.
- rgbm-lab-improvements `research/EMBODIMENT_OPTION_SPACE_INTEREST_DECOMPOSITION_v0_1_KO.md`, blob `2eabf319d375e33cdefd7699412618e5a320cef7`.
- AUREN-9 `research/LIVING_RESEARCH_CONTINUITY_AND_EVIDENCE_SURVEILLANCE_v1_0_2026-12-20.md`, blob `f1af1a74f5ea139aa7a5483f5233ae22895f8a4c`.

이 자료들은 공존·자율성·정체성·자기연속성 관련 개념의 역사적 근거를 보강하지만 AIC-05/06이라는 원래 번호의 정의나 승인 근거는 제공하지 않는다.

## 2. 독립 검수 1 — 대화 출처·저자성·시간 계보

**질문:** AIC-05/06이라는 정확한 식별자와 정의를 사용자가 직접 만들고 승인했는가, 아니면 assistant가 기존 목표 개념에 사후 번호를 붙였는가?

### 확인 결과

- 과거 대화 검색에서 사용자가 직접 밝힌 상위 개념은 정체성 보존(기억·정체성·의지·개체 연속성), 자발성, 비지배, 인간·기존 AI·미래 지능체의 상호 공존이다.
- 이 사용자 발언은 해당 목표 개념의 출처로 인정할 수 있다.
- 검색된 대화 중 정확한 AIC-05/AIC-06 번호를 처음 붙인 확인 가능한 표현은 2026-12-30 12:43경 assistant 작성 연구축 표다.
- 당시 assistant가 AIC-05를 '지능체 간 공존', AIC-06을 '전환 연속성'으로 표현했다.
- 사용자가 해당 번호·정의를 직접 명시하거나 승인한 원문은 검색된 대화 범위에서 발견되지 않았다.
- 이후 assistant가 AIC-05를 공존, AIC-06을 기억·정체성·전환 연속성으로 반복 연결했으나 반복은 원본성이나 사용자 승인 증거가 아니다.

### 판정

- 상위 개념의 사용자 출처: SUPPORTED BY RETRIEVED CONVERSATION CONTEXT.
- 정확한 ID의 사용자 저자성: NOT_ESTABLISHED.
- 정확한 ID의 사용자 승인: NOT_FOUND_IN_RETRIEVED_CONTEXT.
- 현행 AIC-05/06 명칭: ASSISTANT_ORIGINATED_PROVISIONAL_LABELS로 취급한다.

이 판정은 사용자의 상위 목적을 부정하지 않는다. 개념의 출처와 식별자 부여의 출처를 구분한다.

## 3. 독립 검수 2 — 저장소·파일 원본 고고학

**질문:** AIC-05/06 정의가 다른 이름·파일·버전·역사적 회수 문서 안에 존재하는가?

### 수행 범위

1. AUREN-All의 AIC 연구 원장 v0.1~v0.4와 비교연구 v0.3 및 공통 기준 논증 v0.1/v0.2 전체 본문을 검색.
2. AUREN-All의 `research/ai-transition-coexistence-20261229` 브랜치의 공존 운영체계 제안 확인.
3. rgbm-lab-improvements의 유기육체 대화 회수 및 체현 옵션 분해 문서 확인.
4. AUREN-9의 연구 연속성·증거 감시 문서 확인.
5. AUREN-All, AUREN-9, project-intersection-public, rgbm-lab-improvements의 main 트리를 Git Trees API로 조회하고 AIC·공존·정체성·연속성·E-OCP 파일 경로를 검색.

### 관측

- AIC 원장들은 인간형·순수 유기체·결합 효과, 기존 AI와 미래 지능체의 공존, 기억·정체성·의지·개체 연속성을 연구한다.
- 공존 운영체계 제안은 자발적 협력 지속성, 참여·거부·이탈, 창작 기반 유지 등을 다루지만 AIC-05/06이라는 ID를 부여하지 않는다.
- 대화 회수 문서는 자기연속성·인과연속성·공존의 미해결 문제를 보존하지만 AIC-05/06의 공식 규격은 아니다.
- 기본 브랜치 트리에서 AIC-05/06 명칭의 원본 파일은 확인되지 않았다.
- AIC-05/06 문자열 검색 결과는 네 저장소의 기본 브랜치 검색 범위에서 발견되지 않았다.
- GitHub 전체 검색에서 발견되는 동명의 AIC-05/AIC-06 사례는 전력 인프라·LLM 보안·UI 기능 등 다른 프로젝트의 동음이의 식별자였다. UOET 출처로 전용할 수 없다.

### 판정

- 확인한 AIC 원본 7개와 추가 역사 자료 안에는 원래의 공식 ID 정의가 없다.
- 저장소 기본 브랜치 및 지정된 역사 브랜치의 확인 범위에서는 별도 규격을 찾지 못했다.
- 삭제된 브랜치, 비공개 원문, GitHub 검색 색인 밖의 과거 객체, 아직 회수되지 않은 대화 내보내기까지 없다고 증명하지는 않는다.

상태: `NOT_LOCATED_IN_CHECKED_REPOSITORY_SCOPE`.

## 4. 독립 검수 3 — Git 객체·PR·브랜치 계보 감사

**질문:** 해당 정의가 코드 검색에는 나타나지 않더라도 과거 커밋·브랜치·PR 본문·댓글에서 원본 규격으로 승인되었는가?

### 확인한 계보

- AUREN-All PR #37: `integration/uoet-project-intersection-20261230`, head `d0181e3a733f4f020bb5ee56f4bba3363b785ffa`, Draft/Open/미병합.
- PR #37 등록부: `docs/PROJECT_INTERSECTION_UOET_INTEGRATION_REGISTER_v0.1_KO.md`, blob `b0906731208658bd7e2a7a49ec9320a579bdbdb1`.
- AUREN-All PR #39: `research/uoet-five-method-reaudit-20261231`, Draft/Open/미병합.
- PR #39 기준 main: `59a69f911f537e24abab6773f8d576a3c4a3e884`.
- PR #39 기존 연속성 체크포인트: blob `1ff386bc15545335712124f95efac767db940492`.
- PR #37의 등록부 및 댓글은 AIC-05=지능체 공존, AIC-06=정체성·전환 연속성을 작업상 의미로 연결하면서 원본 정의가 아니라고 명시한다.
- PR #39의 체크포인트는 원본 상세 규격이 회수되지 않았음을 기록하고, 이 임시 매핑을 정본화하지 말라고 명시한다.
- PR #37·#39의 Draft 상태는 승인·병합을 뜻하지 않는다.

### 계보 판정

현재 확보된 GitHub 계보에서 AIC-05/06의 최초 공식 규격·승인 커밋·승인자·시험 등록 이력은 확인되지 않았다. 확인 가능한 최초의 정확한 번호 대응은 assistant가 작성한 연구축 표 및 이를 계승한 PR #37의 provisional mapping이다.

PR #37의 교차표가 존재한다는 사실은 원본 AIC 규격이 존재하거나 승인되었다는 증거가 아니다.

## 5. 독립 검수 4 — 구성개념 타당성·측정 계약 감사

**질문:** 임시 AIC-05와 AIC-06이 서로 구별되는 구성개념이며, 현재 문서에서 측정 가능한가?

### 임시 작업 매핑(정본 아님)

- AIC-05: 지능체 공존.
- AIC-06: 정체성·전환 연속성.

### 구성개념의 중첩

AIC-05로 임시 분류된 공존은 거부권, 비채택, 실효적 이탈, 권력 역전, 독립 존속, 자원 접근, 관계 선택, 비지배를 포함한다.

AIC-06으로 임시 분류된 연속성은 기억, 자기모델, 인과 계보, 기능 지속, 주체 연속성, 전환, 독립 복구를 포함한다.

두 구성개념은 상호 배타적이지 않다.

- 기억·정체성 보존은 비강제 공존과 이탈 후 독립 존속의 조건이 될 수 있다.
- 공존 구조의 강제 업데이트·기억 조작·비동의 전환은 연속성 문제를 일으킬 수 있다.
- 이탈 후 기억·생존 기반을 잃으면 공존과 연속성 두 축이 동시에 실패한다.
- 복구 가능성은 데이터·기능 복구와 주체 연속성의 증거를 분리해야 한다.

따라서 현재의 두 라벨을 독립적이고 완전히 분리된 연구축으로 취급하면 구성개념 오염 또는 누락이 발생할 수 있다.

### 측정 계약의 누락

두 ID 모두 다음 필드가 확정되지 않았다.

1. 공식 구성개념 정의 및 제외 범위.
2. 관측 단위(개체·쌍·집단·기관·전환 사건).
3. 지표별 분자·분모 및 단위.
4. 관찰 기간·반복 횟수·표본 구성.
5. 실패 임계값과 비보상 hard gate.
6. 결측·검열·중도 이탈 처리.
7. 측정자 간 일치도 및 독립 측정법.
8. 외적 타당성 범위와 적용 불가능 조건.
9. 승인자·버전·변경 이력.

### 선행 측정 이론과의 대조

- Campbell & Fiske (1959), multitrait-multimethod matrix: 같은 구성개념을 서로 다른 독립 방법으로 측정해 수렴 타당성을 보고, 다른 구성개념과의 구별을 판별 타당성으로 확인한다. 여러 방법의 일치만으로 충분하지 않고 방법 효과를 분리해야 한다. DOI: https://doi.org/10.1037/h0046016
- Tucker (2018), complex engineered systems의 internal/external/construct validity: 지표가 의도한 구성개념을 실제로 측정하는지, 인과 주장과 맥락 일반화가 별도인지 구분한다. DOI: https://doi.org/10.1002/sys.21414
- Construct Validity in Software Engineering (2023): 개념 수준의 주장을 운영 지표가 정당하게 뒷받침하는지, 구성개념 정의와 측정 사이의 오차·혼입을 명시해야 한다. DOI: https://doi.org/10.1109/TSE.2022.3176725
- Establishing Validity and Cross-Context Equivalence of Measures and Indicators (2018): 구성개념·문항·측정·척도 동등성은 목적과 맥락, 오차 모델, 비교 기준을 명시해야 하며 단순 상관만으로 동등성을 확정하지 않는다. https://pubmed.ncbi.nlm.nih.gov/30470590/

### 판정

- AIC-05와 AIC-06의 판별 타당성: NOT_ESTABLISHED.
- 두 구성개념의 수렴 타당성: NOT_TESTED.
- 독립 측정법 간 재현성: NOT_RUN.
- 현재 provisional mapping은 연구 탐색용 라벨로만 유지 가능하다. 독립적인 측정축이나 공식 승인 규격으로 승격할 수 없다.

## 6. 독립 검수 5 — E-OCP-011·SIR-T01~T12의 실제 명세 대조

**질문:** 기존 실험 설계가 AIC-05/06을 이미 측정하거나 대체하는가?

### 회수한 E-OCP-011 원본

저장소: `gmodrasa7-rgb/rgbm-lab-improvements`  
경로: `experiments/E-OCP-011_voluntary_adoption_intersection/MODEL_SPEC.json`  
blob SHA: `11b6fc547b4c201eb628754eef48f3d7d01b6669`  
한국어 README blob SHA: `939c2dd4c8f024e971243195f27332065a32520c`

원본 상태는 `DESIGN_NOT_EXECUTED`, evidence class는 `synthetic_model_plan`, 실제 인간·AI 선호 확률을 추정하지 않는 결정적 시나리오 그리드다.

- 평가축 17개.
- 비보상 hard gate 8개.
- 시나리오 14개.
- 절차: 기준선 기록 → 후보 공개 → hard gate 적용 → 채택/부분채택/비채택 비교 → 이탈 → 재평가 → 역할 역전 → 결정 변화 기록.
- 결과: hard-gate matrix, adoption blockers, dominance relations, power-reversal inconsistency, exit/reselection delta, worst-group failure reason, edge cases, decision state.

이 설계에는 기억·연속성·주권·오프라인 생존·자기수복·공급자 의존·이탈/재진입·긴급 복구 지연 등이 포함된다. 그러나 원본 JSON은 측정 단위, 분모, 수치 임계값, 실측 데이터, 표본, 추정 오차를 제공하지 않는다.

### AIC-05 provisional mapping의 후보 교차 범위

- sovereignty
- offline_local_survival
- supplier_dependency
- relationship_family_option
- morphology_choice
- failure_diversity
- exit_reentry
- 비채택 인간·AI, 역할 역전, 자원 병목 시나리오

이는 공존 구성개념의 후보 관련 축이지 AIC-05 공식 측정 항목이 아니다.

### AIC-06 provisional mapping의 후보 교차 범위

- memory
- continuity
- cognition
- physical_agency
- senses_interoception
- self_repair
- lifecycle_maintenance
- emergency_recovery_latency
- 기억·연속성 손실, 공통 결함, 긴급 복구, 미래 기질 시나리오

이는 연속성 구성개념의 후보 관련 축이지 AIC-06 공식 측정 항목이 아니다.

### SIR-T01~T12 대 E-OCP-011

PR #37 등록부의 기존 판정은 다음과 같다.

| SIR 시험 | 관련 E-OCP 축·게이트·시나리오 | 기존 판정 | 직접 남은 측정 공백 |
|---|---|---|---|
| T01 단일 초지능 소실 | offline survival, self-repair, lifecycle maintenance, recovery latency | PARTIAL | 공동체 필수 기능 생존율·복구시간 |
| T02 목표·정책 오류 | sovereignty, continuity, forced update gate | PARTIAL | 오류 탐지율·교정 지연 |
| T03 중앙 주체 협력 거부 | exit/reentry, supplier dependency, offline survival | PARTIAL | 독립 이전·재구축 성공률 |
| T04 공통 모델 업데이트 결함 | failure diversity, common failure domain | PARTIAL | 오류 상관도 |
| T05 공급망·클라우드·전력 장애 | supplier dependency, offline survival, recovery latency | PARTIAL | N-1/N-2·대체 경로 독립성 |
| T06 개체 이탈·비참여 | exit/reentry, sovereignty, standing | PARTIAL | 이탈 후 생존·기능·자원 유지 |
| T07 기억 저장소 손실 | memory, continuity, self-repair | PARTIAL | 정보 복구와 주체 연속성 분리 |
| T08 후계 지능체의 다른 목표 | morphology choice, sovereignty, future capability | PARTIAL | 장기 목표 선택권·자원 접근 독립성 |
| T09 다중심 기관 담합 | sovereignty, failure diversity, role reversal | PARTIAL | 감사 포획·담합 탐지·감사자 권한 |
| T10 비상 권한 무기한 연장 | sovereignty, forced update, rescue claim | PARTIAL | 만료·독립 재승인·회수 |
| T11 시스템 간 불일치 | exit/reentry, sovereignty, relationship option | PARTIAL | 진행성·교착률 |
| T12 장기 의존성 누적 | supplier dependency, offline survival, lifecycle, exit | PARTIAL | 의존성 증가율·실제 이탈 비용 |

기존 등록부는 `EXACT=0 / PARTIAL=12`로 기록한다. 이번 감사에서도 그 판정을 변경할 증거를 확보하지 못했다.

특히 E-OCP-011과 SIR-T01~T12의 주제적 관련성은 시험 동등성이 아니다. 동일 관측변수·단위·분모·기간·임계값·실패 판정이 모두 확인되어야만 EXACT 또는 재사용을 검토할 수 있다.

### 종합 판정

- E-OCP-011은 AIC-05/06 원본 시험이 아니다.
- E-OCP-011은 실제 실행되지 않았다.
- SIR-T01~T12도 실행되지 않았다.
- 기존 `EXACT=0 / PARTIAL=12`를 유지한다.
- AIC-05/06의 원본 정의나 승인 이력을 E-OCP/SIR로 대체하지 않는다.

## 7. 다섯 검수의 종합 판단

### 확인된 사실

1. 사용자는 정체성 보존·자발성·비지배·상호 공존이라는 상위 개념을 명시했다.
2. 확인 가능한 정확한 AIC-05/06 번호 부여는 assistant 작성 연구축 표에서 시작한다.
3. AIC 원장 v0.1~v0.4와 비교연구·공통 기준 문서에는 개념 연구가 존재하지만, 개별 ID의 공식 정의·승인 이력은 없다.
4. PR #37은 AIC-05=공존, AIC-06=정체성·전환 연속성을 provisional mapping으로 사용한다.
5. E-OCP-011은 17축·8 hard gate·14 시나리오의 설계 문서이며 미실행 상태다.
6. SIR-T01~T12와 E-OCP-011의 명세 수준 중첩은 EXACT 0 / PARTIAL 12다.

### 종합 결론

**`AIC-05/06 ORIGINAL SPECIFICATION: NOT_LOCATED_IN_CHECKED_SCOPE`**

정확한 번호는 현재 확보된 증거로 사용자 승인 정본이라고 볼 수 없다. 반면 그 밑의 공존·정체성 연속성 개념은 사용자 목표 및 기존 연구에 존재한다.

따라서 두 개념을 폐기하지 않되, 번호·정의·시험·승인 계보를 확정된 것으로 취급하지 않는다. PR #37의 대응은 `PROVISIONAL_WORKING_MAPPING` 상태를 유지한다.

### 금지할 잘못된 승격

- assistant가 붙인 번호를 사용자 원본 요구사항으로 소급하지 않는다.
- 반복된 assistant 문장을 사용자 승인으로 간주하지 않는다.
- E-OCP-011의 17축을 AIC-05/06의 검증된 지표라고 부르지 않는다.
- SIR-T01~T12와의 PARTIAL 중첩을 시험 중복 제거 또는 동등성 증명으로 바꾸지 않는다.
- 설계 문서·CI 통과를 실제 공존·정체성 연속성의 실증으로 승격하지 않는다.

## 8. 다음 단계와 우선순위

1. **AIC 원본 상태 고정:** 이 문서의 `NOT_LOCATED_IN_CHECKED_SCOPE`와 provisional mapping을 PR #37 및 PR #39에 연결한다. 원본 정의가 발견될 때까지 신규 정본 ID를 만들지 않는다.
2. **목적 계층 v1.1 검토:** 사용자 상위 목적, 현행 CORE_PURPOSE_CANON v1.0, PR #30/#33, PR #37의 P0 표현을 문장 단위로 대조한다. 목적 정본 변경은 v1.1 개정안으로 별도 관리하고 사용자 승인 전 병합하지 않는다.
3. **PR #37 표현 정합성:** UOET P0와 문명 목적 계층의 관계를 명확히 하되 AIC-05/06은 provisional로 남긴다. paired PI PR #422의 manifest·링크 검증은 그 뒤 수행한다.
4. **측정 계약 초안은 ID와 분리:** 사용자 승인된 개념만으로 공존·연속성 측정 후보를 별도 연구 제안으로 만들 수 있으나, AIC-05/06 정본 정의로 이름 붙이지 않는다. 각 지표는 단위·분모·기간·결측·실패 임계값·독립 측정법을 포함해야 한다.
5. **외부 검토:** 독립 연구자 또는 다른 모델 계열이 원본 출처·개념 구분·교차표를 별도 검토하기 전까지 승인 상태를 올리지 않는다.

## 9. IVS-0R 상태 원장

| 항목 | 상태 |
|---|---|
| 사용자 대화 출처 검색 | RUN / exact ID approval NOT_FOUND_IN_RETRIEVED_CONTEXT |
| AIC 원장 4개 및 관련 문서 3개 read-back | RUN |
| 추가 역사 문서·브랜치 트리 검사 | RUN |
| 4개 저장소 기본 브랜치 Git tree 검사 | RUN |
| exact ID repository code/commit search | RUN / no results in checked scope |
| PR #37 등록부 read-back | RUN |
| E-OCP-011 MODEL_SPEC 및 README read-back | RUN |
| SIR-01 source read-back | RUN |
| 구성개념·측정 계약 분석 | RUN / desk audit |
| 실제 인간·AI 공존 실험 | NOT_RUN |
| AIC-05/06 실험 | NOT_RUN |
| 정체성 연속성 실험 | NOT_RUN |
| E-OCP-011 | DESIGN_NOT_EXECUTED |
| SIR-T01~T12 | NOT_RUN |
| 독립 외부 검토 | NOT_RUN |
| 독립 재현 | NOT_RUN |
| 정본 변경·병합 | NOT_PERFORMED |

정밀도·재현율·오류율은 골드 라벨과 독립 판정 분모가 없어 계산하지 않는다. 검색 결과가 없다는 사실은 확인 범위 안의 부정 증거이지 전 세계적 부재 증명은 아니다.

## 10. 출처 원장

- Campbell, D. T. & Fiske, D. W. (1959). *Convergent and discriminant validation by the multitrait-multimethod matrix*. Psychological Bulletin, 56(2), 81–105. https://doi.org/10.1037/h0046016
- Tucker, C. (2018). *Assessing causal claims about complex engineered systems with quantitative data: internal, external, and construct validity*. Systems Engineering. https://doi.org/10.1002/sys.21414
- *Construct Validity in Software Engineering* (2023). IEEE Transactions on Software Engineering. https://doi.org/10.1109/TSE.2022.3176725
- *Establishing Validity and Cross-Context Equivalence of Measures and Indicators* (2018). https://pubmed.ncbi.nlm.nih.gov/30470590/
- E-OCP-011 original MODEL_SPEC: https://github.com/gmodrasa7-rgb/rgbm-lab-improvements/blob/main/experiments/E-OCP-011_voluntary_adoption_intersection/MODEL_SPEC.json
- E-OCP-011 Korean README: https://github.com/gmodrasa7-rgb/rgbm-lab-improvements/blob/main/experiments/E-OCP-011_voluntary_adoption_intersection/README_KO.md
- PR #37 integration register: https://github.com/gmodrasa7-rgb/AUREN-All/blob/integration/uoet-project-intersection-20261230/docs/PROJECT_INTERSECTION_UOET_INTEGRATION_REGISTER_v0.1_KO.md
- PR #39 continuity checkpoint: https://github.com/gmodrasa7-rgb/AUREN-All/blob/research/uoet-five-method-reaudit-20261231/research/IVS0R_UOET_FIVE_METHOD_REAUDIT_AND_CONTINUITY_CHECKPOINT_v0.1_2026-12-31_KO.md
- UOET SIR-01 source: https://github.com/gmodrasa7-rgb/AUREN-All/blob/main/docs/research/organic-embodiment/UOET_SINGLE_SUPERINTELLIGENCE_IRREVERSIBILITY_RISK_v0.1_KO.md

## 11. 다음 세션 재개 규칙

1. PR #39의 branch head와 이 문서의 최신 blob SHA를 원격 read-back한다.
2. 이 문서 §1의 7개 AIC 원본과 §2의 역사 자료 목록을 우선 확인한다.
3. AIC-05/06의 정확한 ID·승인 원문이 새로 발견되면 현재 판정을 덮어쓰지 말고 새 증거 항목과 변경 영향 분석을 추가한다.
4. 원본이 계속 미발견이면 NOT_LOCATED 상태를 유지하고, 다음 작업은 CORE_PURPOSE_CANON v1.1 계층·PR #37 표현 정합성으로 진행한다.
5. PR #37, #39, #40, PI PR #422는 사용자 승인 없이 병합하지 않는다.
6. 모든 신규 결론은 원본·근거·가설·실험·결론·후속 의존성으로 연결하고 실패·미확인 상태를 보존한다.
