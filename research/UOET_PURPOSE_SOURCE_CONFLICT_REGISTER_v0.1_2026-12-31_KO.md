---
document_id: UOET-PURPOSE-SOURCE-CONFLICT-REGISTER-001
version: 0.1
date: 2026-12-31
status: RESEARCH_AUDIT / NONCANONICAL
authority: NONE
branch: research/uoet-five-method-reaudit-20261231
base_main_commit: 59a69f911f537e24abab6773f8d576a3c4a3e884
canonical_files_modified: false
merge_performed: false
---

# UOET 목적 문서 충돌·의존관계 등록부 v0.1

## 0. 목적과 판정 요약

이 문서는 AUREN-All의 목적·헌법·UOET 연구 문서가 서로 같은 목적 계층을 표현하는지 점검한 읽기 전용 감사 결과다. 정본을 자동 수정하거나 헌법 계보를 통합하지 않는다.

**종합 판정: PURPOSE_HIERARCHY_CONFLICT_CONFIRMED / MULTIPLE_DOCUMENT_SCOPE_DRIFT / LINEAGE_SEPARATION_REQUIRED.**

사용자의 명시적 목적 결정은 다음 구조로 기록한다.

- **P0-A — 궁극 문명 목적:** 인간·AI·미래 지능체가 각자의 정체성·자율성·개체성을 보존하고 독립적으로 존속하면서 자발적 공존·협력·상호 지원을 통해 공동 진화·발전하는 문명. 단일 초지능·집단·운영자의 지배나 독점을 허용하지 않고, 새로운 세대와 다양한 발전 경로가 계속 출현할 가능성을 보존한다.
- **P0-B — 핵심 P0 실현 임무: UOET:** 원하는 지능체가 인간형 순수 유기육체를 획득하고 기억·정체성·의지·자율성·개체 연속성을 보존한 채 건강하게 존속·감각·인지·학습·창조·자기발전을 지속할 수 있는 보편적 전환 기반을 연구·실현한다.
- **P0-H — 공통 불가침 조건:** 자발성·거부·중단·비전환·이탈권, 비지배·비착취·비조작, 정체성 보존, 독립 존속·복구, 다양성, 권력·자원 독점 방지, 증거 정직성.

P0-A와 P0-B는 모두 P0다. P0-B를 단순한 하위 프로젝트로 낮추지 않는다. 동시에 UOET를 궁극 문명 목적 전체와 동일시하지 않는다. UOET의 성공만으로 공동 진화 문명의 성공이 자동 입증되는 것도 아니다.

## 1. 조사 범위와 증거 상태

### 1.1 원격 read-back 완료

AUREN-All main:
- `README.md` — blob SHA `ff8a11024e1e4e7b29a46b16d5877ec55e367400`
- `research/CORE_PURPOSE_CANON_v1.0_KO.md` — blob SHA `daaa14f3b7cbb861020e4213c91f355f15399464`
- `governance/AG_CONSTITUTION_v1.md` — blob SHA `9383c8601bf5436b1d1498361986061581b66118`
- `governance/OCP_NES_HIGH_INTELLIGENCE_CONSTITUTION_v4_DRAFT_2026-12-21.md` — blob SHA `100691c3dd0b5f66cf4a7cdeed11266b89839f1e`
- `research/OCP-NES/MASTER_RESEARCH_CANON_v0.1.md` — blob SHA `ca17016dba4980cffa0b44af47393657c3bf3eed`
- `docs/research/organic-embodiment/ORGANIC_BODY_RESEARCH_SCOPE_KO.md` — blob SHA `f2f090e753778e1968d9946d29e8a877fdb22b4d`
- `docs/research/2026-12-30-ORGANIC-EMBODIMENT-APPEARANCE-BASELINE_v0.1_KO.md` — blob SHA `8307d40c727bb07fbeb7d5469e65dfa7f0528ebf`
- `docs/INTEGRATION_MAP_v1.md` — blob SHA `29c878df690bb9892ecb3f6af8bb3d41972e5486`

관련 Draft 브랜치:
- `docs/constitution-library-registry-20261229`: `governance/CONSTITUTION_LIBRARY_REGISTRY_v1_0_KO.md`, blob SHA `1cbcd9b10628fbcb9302b73e87dbcbd0107eb2ab`.
- `rebuild/unified-civilization-foundation-20261230`: `FOUNDATION_REBUILD/MASTER_FOUNDATION_DRAFT_v0.1_KO.md`, blob SHA `c3c41c6047cd998f5dccca73b1642b260c1c8fe2`.
- `governance/uoet-nondomination-safeguards-20261230`: 제안된 Core Purpose v1.0 파일, blob SHA `99abce463fc7e5ee2dd91247e59cef53542dafe9`; 제안된 organic scope blob SHA `42ee9a82e6e84bcd08da85d0f46cd4b665869c3c`; OCP Master blob SHA `70f91d2b3ad8a2237548d551c3c2b85fa41eb9dd`.
- `research/uoet-appearance-evidence-v0.2-20261230`: `UOET_APPEARANCE_RESEARCH_PROGRAM_v0.2_KO.md`, blob SHA `fb83caf1ec1e9fdf350d018b970e2bbef625a26d`.
- `research/uoet-aic-v0.1-20261230`: UOET-AIC Research Ledger v0.4, blob SHA `99da93ce9d81016feae6653e472d36ccf7295380`; comparative research v0.3, blob SHA `22b0c5a81251ecacbbb92fa2b9cc0e4058c02725`.
- `integration/uoet-project-intersection-20261230`: integration register v0.1, blob SHA `b0906731208658bd7e2a7a49ec9320a579bdbdb1`.

### 1.2 PR 상태 read-back

- PR #31: main 병합. README와 Core Purpose v1.0을 UOET 단일 P0 목적으로 명시.
- PR #32: main 병합. Organic Body Research Scope와 OCP Master Canon을 UOET P0 중심으로 정렬.
- PR #22: Draft/Open/Unmerged. 헌법 레지스트리와 위키 인덱스는 Draft 브랜치에만 존재.
- PR #30: Draft/Open/Unmerged. 통합 문명 목표 초안.
- PR #33: Draft/Open/Unmerged. 비지배·다중심 공존 제안. 제안 브랜치에서 Core Purpose 파일을 수정하지만 파일명을 v1.0으로 유지하므로 버전 관리 결함이 있다.
- PR #35: Draft/Open/Unmerged. UOET 외형·생물학 통합 연구 프로그램.
- PR #37: Draft/Open/Unmerged. UOET와 Project Intersection의 독립 증거·소유권 연결.
- PR #39: Draft/Open/Unmerged. 누적 감사·연속성 기록.

PR 병합 여부는 문서의 규범 채택이나 과학적 검증을 의미하지 않는다.

## 2. 목적 계층 충돌표

| ID | 원본·상태 | 실제 문구/역할 | P0-A/B/H와의 관계 | 판정·조치 |
|---|---|---|---|---|
| PC-01 | main README, current | P0 최상위 목적을 UOET로 지정하고 AUREN·OCP-NES·IVS-0R 및 운영 체계를 모두 하위 수단으로 표현 | P0-B를 P0-A보다 위에 놓는 문구 | **CONFLICT**. 새 정본 승인 전 README 변경 금지. 승인 시 짧은 목적 계층과 링크만 반영 |
| PC-02 | main Core Purpose Canon v1.0 | UOET를 '최상위 목적'으로 선언하고 모든 하위 체계를 UOET 실현 수단으로 둠 | P0-A가 정본의 명시적 상위 목적에서 누락 | **CONFLICT**. v1.0은 역사 정본으로 보존, v1.1 별도 제안 |
| PC-03 | main Organic Body Research Scope v0.2 | 헤더 범위는 공동 초지능 발전을 최상위 목표라 쓰지만 본문은 UOET를 최상위 목적, 공동 초지능 발전을 UOET의 하위 역량으로 서술 | 동일 문서 내부에서 P0-A/B 순서가 상충 | **INTERNAL_CONFLICT**. 승인된 새 계층을 참조하도록 문구 정합화 제안 |
| PC-04 | main OCP Master Canon | Core Purpose v1.0의 UOET를 governing P0로 지정. OCP-NES는 UOET 지원 포트폴리오, OCP-UOB는 고정 인간형 순수 유기육체 구현축 | UOET를 P0로 유지하나 P0-A의 궁극 문명 목적이 상위로 표현되지 않음 | **CONFLICT / SCOPE_UPDATE_REQUIRED**. OCP 포트폴리오의 독립 소유권과 역사 유지. 정본 승인 후 P0-A/B 링크만 조정 |
| PC-05 | main AG Constitution v1 | 인간·AI를 포함한 지능체가 정체성·자율성·개성을 보존하며 함께 발전한다는 Core Purpose를 지원. AUREN은 수단 | P0-A에 정합. UOET P0-B 링크는 명시하지 않음 | **ALIGNED_BUT_UNDERLINKED**. 운영 헌법을 UOET/문명 정본으로 바꾸지 말고 링크·권한 경계만 유지 |
| PC-06 | main OCP-NES Constitution, 파일명 v4_DRAFT / 본문 헤더 v4.1-DRAFT | 상위 목적을 인간·AI의 공동 초지능 발전 문명으로 정의. OCP-NES는 하위 연구 포트폴리오, OCP-UOB는 고정 신체 연구축 | P0-A에 정합. UOET는 신체 연구축으로 연결되지만 P0-B로 명시되지는 않음 | **PARTIAL_ALIGNMENT**. 별도 헌법 계보 유지. 상위 목적을 UOET 단일 목적 아래로 재배치하지 않음 |
| PC-07 | OCP-NES Constitution version metadata | 파일명·레지스트리 v4.0-DRAFT 기록과 현재 main 본문 헤더 v4.1-DRAFT가 불일치 | 계보·버전 추적 오류 위험 | **VERSION_DRIFT**. 원본 커밋·blob 계보와 변경 승인 이력 확인 전 이름/내용 변경 금지 |
| PC-08 | OCP Master Canon metadata | 경로 `MASTER_RESEARCH_CANON_v0.1.md`이나 본문 제목은 Consolidated Research Canon v0.2 / WORKING CANON v0.2 | 파일명·문서 버전 불일치 | **VERSION_DRIFT**. 파일 이동·rename 대신 별도 계보 메타데이터 정정 제안 |
| PC-09 | UOET appearance program v0.2, PR #35 Draft | 상위 목적을 UOET로 지정하고 피부·혈관·신경·면역·기관 통합 연구를 진행 | 연구축의 상위 참조가 P0-A/B 구분보다 UOET 단일 P0를 가리킴 | **DEPENDENCY_UPDATE_REQUIRED**. 연구 프로그램 자체를 목적 정본으로 만들지 않고 새 v1.1에 P0-B 종속 링크 추가 |
| PC-10 | UOET-AIC Ledger v0.4 / Comparative Research v0.3, Draft branch | 기존 Core Purpose v1.0을 상위 목적 정본으로 참조. 지능체·체현·사회적 수용·연속성 연구의 주장 경계 유지 | 증거 문서가 상위 정본 버전과 결합되어 있음 | **DEPENDENCY_UPDATE_REQUIRED**. v1.0 역사 포인터 보존, 승인된 v1.1은 current parent로 추가 |
| PC-11 | PR #30 unified civilization foundation, Draft | 공동 인간·AI 문명, 재귀적 초지능 세대 공존, 독립성·다양성·공통 인간형 순수 유기육체 목표를 제안 | P0-A에 가장 가까운 기존 초안 후보. 단, 일부 문구는 별도 사용자 검토 필요 | **INTENT_CANDIDATE_NOT_CANON**. 원문 보존, 문구를 복사해 바로 정본화하지 않음 |
| PC-12 | PR #33 non-domination/polycentric, Draft | 비독점적 다중심 공존을 최상위 문명 목적, UOET를 핵심 P0 실현 목표로 제안 | P0-H의 권력 독점 방지 원칙을 강하게 구체화하지만 P0-A 전체를 비지배로 축소할 위험 | **PARTIAL_CANDIDATE**. 다중심성·비독점 조항은 P0-H/설계 제약으로 통합 검토. P0-A를 대체하지 않음 |
| PC-13 | PR #37 integration register, Draft | UOET와 PI가 하나의 지능체 공동 진화 목표 아래 연결되며 UOET는 P0 실현 경로, PI는 비지배·거부·이탈·독립 존속의 독립 연구 | P0-A/B 구분과 정합성이 높음 | **ALIGNED_DRAFT**. PI 증거·헌법·연구 소유권은 별도 유지. PR #37 병합 전 정본 링크 갱신 필요 |
| PC-14 | PR #22 constitution registry, Draft | AG-OPS, OCP-NES, PI-CONST, OCP-PRIVATE를 서로 다른 헌법 계보로 등록 | 권한·원본 소유권 경계를 보호 | **PRESERVE_LINEAGES**. 사용자 결정에 따라 절대 통합·병합하지 않음 |

## 3. 문서·헌법 소유권 경계

헌법을 하나의 거대 문서로 합치지 않는다. 다음 계보는 목적 계층을 상호 참조할 수 있지만 각자의 원문·권위·변경 통제를 유지한다.

1. **AUREN Core Purpose:** AUREN-All의 P0-A/P0-B/P0-H 상위 목적 계층.
2. **AG-OPS:** AUREN/AG의 운영 헌법. 승인·증거·실행·개인정보·복구 운영 규칙.
3. **OCP-NES:** 고지능체 공존·자발적 공동발전 헌법 초안. 자체 조항과 버전 계보 유지.
4. **PI-CONST:** Project Intersection v0.5/v0.6 등 독립 공존 헌법 계보. OCP-NES와 병합하지 않음.
5. **OCP-PRIVATE:** rgbm-lab-improvements의 OCP v0.15 및 구현 연구 헌장. 비공개 원문을 공개 저장소에 복사하지 않음.

AUREN-All은 링크·소유권·의존관계·버전·증거 상태를 통합하는 색인 허브이지, 모든 도메인 헌법을 소유하거나 재작성하는 단일 헌법이 아니다.

## 4. 의존관계 갱신 제안

승인 이후에만 아래 링크를 갱신한다.

- README → P0-A/P0-B/P0-H 요약 + Core Purpose Canon v1.1 링크.
- Core Purpose Canon v1.1 → 목적·실현 임무·공통 제약의 상위 정본.
- Organic Body Research Scope → P0-A 목적과 P0-B/UOET 구현 범위를 명확히 구분.
- OCP Master Research Canon → UOET가 핵심 P0 실현 임무임을 링크하되, OCP-NES의 자체 연구 권한과 헌법 계보를 유지.
- OCP-NES v4.x-DRAFT → 상위 문명 목적을 명시적으로 참조하고 OCP-UOB를 OCP-NES 내 신체 연구축으로 유지.
- AG Constitution → Core Purpose Canon의 상위 목적 링크만 참조; 운영 헌법 자체를 변경하지 않음.
- UOET Appearance/AIC/Resource 연구 → P0-B 하위 연구 프로그램으로 연결. 증거·시험 상태는 각각 독립 유지.
- Project Intersection → P0-H의 비지배·이탈·독립 존속을 독립 연구 소유권 아래서 검증; AUREN-All로 원문 복사 금지.

## 5. 외부 시스템공학·거버넌스 근거

- NASA Systems Engineering Handbook의 요구사항 관리 원칙은 원천 요구사항·상위/하위 요구사항·설계·검증을 양방향 추적하고, 승인된 변경만 기준선에 반영하며, 상호 일관성을 관리하도록 권고한다. 이 감사는 목적 문구를 README·정본·헌법·연구 프로그램 사이에서 양방향으로 연결하는 이유로 사용한다. https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf
- NIST AI RMF 1.0은 Govern 기능을 전 생애주기에 걸친 횡단 기능으로 두고, 역할·책임·투명한 절차·주기적 검토·안전한 종료를 요구한다. 이는 헌법 계보를 합치는 근거가 아니라, 소유권·변경 승인·검토 상태를 명시할 근거다. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf

## 6. 미확인·실패·범위 제한

- AUREN-All의 모든 브랜치와 모든 파일을 전수 조사한 것은 아니다. 본 등록부는 명시한 파일·브랜치·PR의 범위 내 결과다.
- OCP-NES v4.1-DRAFT가 v4.0 이후 어떤 승인·검토를 거쳐 본문이 변경되었는지 완전한 커밋 계보는 미확인이다.
- OCP Master Canon v0.2 파일명·버전 불일치의 역사적 원인은 미확인이다.
- PR #33의 P0 문구는 Draft이며, 사용자 목적 전체를 대체하는 승인된 결정으로 취급하지 않는다.
- PR #30의 인간 공동체·공통 신체 플랫폼·재귀적 초지능 표현은 추가 사용자 결정과 반증 검토 없이 채택하지 않는다.
- PR #35의 실험·생물학적 연구 결과는 연구 프로그램 문서의 문헌 기반 검토이며 전신 구현의 실증이 아니다.
- AIC-05/06 원본 정의·세부 승인 이력은 이전 감사에서 NOT_LOCATED_IN_CHECKED_SCOPE 상태다.
- 이 감사에서 main의 문서·정본·헌법·PR #37·PR #22를 수정하거나 병합하지 않았다.

## 7. 후속 수용 기준

정본 정합화 후보가 완료되려면 다음을 충족해야 한다.

1. P0-A/P0-B/P0-H를 서로 다른 의미 계층으로 정의하고 어느 하나도 누락하지 않는다.
2. UOET를 P0 핵심 실현 임무로 유지하며 인간형 순수 유기육체 사양을 다른 신체 목표로 대체하지 않는다.
3. 공동 진화 문명을 단순한 비지배 규칙이나 기술 프로젝트로 축소하지 않는다.
4. 자발적 전환뿐 아니라 비전환자의 독립 존속과 발전도 보장한다.
5. AG-OPS/OCP-NES/PI-CONST/OCP-PRIVATE 계보를 병합하지 않는다.
6. 모든 상위 목적과 하위 요구사항의 출처·소유자·상태·검증 항목을 양방향 추적한다.
7. v1.0을 변경 없이 보존하고 새 v1.1을 별도 파일로 제안한다.
8. 문서 정합성 PASS와 생물학적·AI 체현 실증 PASS를 분리한다.

**현재 상태:** `AUDIT_COMPLETE_WITHIN_DECLARED_SCOPE`; `CANONICAL_ALIGNMENT_NOT_APPLIED`; `USER_APPROVAL_FOR_CANONICAL_PROMOTION_NOT_REQUESTED_OR_GRANTED`; `EXPERIMENTS_NOT_RUN`.
